"""Build the Java input bridge for a retained GameMaker Android runner (API 21+)."""
from pathlib import Path
import os
import re
import struct
import subprocess

PACKAGE = 'com.arkintide.nuclearthronentte'
ANDROID = 'http://schemas.android.com/apk/res/android'


def register_extension(xml):
    """Append strings, preserving all ids and resource mappings in the UTF-16 AXML."""
    def header(data, offset):
        return struct.unpack_from('<HHI', data, offset)

    if header(xml, 0) != (3, 8, len(xml)):
        raise ValueError('Expected Android binary XML')
    kind, size, length = header(xml, 8)
    count, styles, flags, start, style_data = struct.unpack_from('<5I', xml, 16)
    if (kind, size, styles, flags, start, style_data) != (1, 28, 0, 0, 28 + count * 4, 0):
        raise ValueError('Unknown manifest string pool layout')
    offsets = list(struct.unpack_from(f'<{count}I', xml, 36))
    pool = bytearray(xml[8 + start:8 + length])
    names = []
    for pos in offsets:
        n, = struct.unpack_from('<H', pool, pos)
        if n >= 32768:
            raise ValueError('Unexpected string length')
        names.append(pool[pos + 2:pos + 2 + 2*n].decode('utf-16le'))
    for name in ['YYNumExtensionClasses', 'YYExtensionClass0', 'YYExtra']:
        if name in names:
            raise ValueError('Check existing runner extensions before adding YYExtra')
        offsets.append(len(pool))
        names.append(name)
        pool.extend(struct.pack('<H', len(name)) + name.encode('utf-16le') + b'\0\0')
    pool.extend(bytes(-len(pool) % 4))
    count = len(names)
    start = 28 + 4 * count
    result = bytearray(xml[:8])
    result.extend(struct.pack('<HH6I', 1, 28, start + len(pool), count, 0, 0, start, 0))
    result.extend(struct.pack(f'<{count}I', *offsets) + pool)
    null = 0xffffffff
    tag = names.index('meta-data')

    def node(line, key, value, is_string):
        def attr(name, value, string):
            return struct.pack('<IIIHBBI', names.index(ANDROID), names.index(name),
                               value if string else null, 8, 0, 3 if string else 16, value)
        return (struct.pack('<HHIIIII6H', 0x102, 16, 76, line, null, null, tag, 20, 20, 2, 0, 0, 0)
                + attr('name', names.index(key), True) + attr('value', value, is_string)
                + struct.pack('<HHIIIII', 0x103, 16, 24, line, null, null, tag))

    pos = 8 + length
    added = 0
    while pos < len(xml):
        kind, size, n = header(xml, pos)
        if n < 8 or pos + n > len(xml):
            raise ValueError('Invalid XML chunk')
        result.extend(xml[pos:pos+n])
        if kind == 0x102 and names[struct.unpack_from('<I', xml, pos + 20)[0]] == 'application':
            line, = struct.unpack_from('<I', xml, pos + 8)
            result.extend(node(line, 'YYNumExtensionClasses', 1, False))
            result.extend(node(line, 'YYExtensionClass0', names.index('YYExtra'), True))
            added += 1
        pos += n
    if added != 1:
        raise ValueError('Expected exactly one application')
    struct.pack_into('<I', result, 4, len(result))
    return bytes(result)

# Only the three project sources are dexed. API declarations and the event recorder
# live on the host classpath, never in the game. The runner supplies their real ABI.
API = {
    PACKAGE + '.ExtensionBase': '''public class ExtensionBase {
        public boolean onKeyDown(int code, android.view.KeyEvent event) {return false;}
        public boolean onKeyUp(int code, android.view.KeyEvent event) {return false;}
    }''',
    PACKAGE + '.RunnerActivity': '''public abstract class RunnerActivity extends android.app.Activity {
        public static RunnerActivity CurrentActivity;
    }''',
    PACKAGE + '.R': 'public final class R {}',
    'androidx.core.content.ContextCompat': '''public class ContextCompat {
        public static native int checkSelfPermission(android.content.Context c, String permission);
    }''',
    'androidx.core.app.ActivityCompat': 'public class ActivityCompat {}',
    'androidx.core.content.FileProvider': '''public class FileProvider {
        public static native android.net.Uri getUriForFile(android.content.Context c, String a, java.io.File f);
    }''',
    'com.yoyogames.runner.RunnerJNILib': '''public class RunnerJNILib {
        public static String events = "";
        public static int jCreateDsMap(String[] keys, String[] values, double[] numbers) {return 42;}
        public static void DsMapAddString(int id, String key, String value) {events += key+"="+value+";";}
        public static native void DsMapAddDouble(int id, String key, double value);
        public static void CreateAsynEventWithDSMap(int id, int type) {
            if(id != 42 || type != 70) throw new AssertionError(); events += "|";
        }
    }''',
}
TEST = '''import com.yoyogames.runner.RunnerJNILib;
import android.view.KeyEvent;
public class VolumeTest {
    public static void main(String[] args) {
        YYExtra bridge = new YYExtra();
        KeyEvent first = new KeyEvent(0), repeat = new KeyEvent(1);
        assert !bridge.onKeyDown(24,first);
        bridge.SetVolumeControl(1);
        assert !bridge.onKeyDown(27,first);
        assert bridge.onKeyDown(24,first) && bridge.onKeyDown(24,repeat) && bridge.onKeyDown(24,first);
        assert bridge.onKeyDown(25,first) && bridge.onKeyUp(24,first) && bridge.onKeyUp(24,first);
        assert bridge.onKeyUp(25,first);
        bridge.onKeyDown(25,first);
        bridge.SetVolumeControl(0);
        assert !bridge.onKeyUp(25,first);
        bridge.SetVolumeControl(1);
        bridge.onKeyDown(25,repeat);
        bridge.onKeyDown(25,first);
        bridge.onKeyUp(25,first);
        String expected = "";
        for(String code : new String[]{"+up", "+down", "-up", "-down", "+down", "+down", "-down"})
            expected += "type=volumeButton"+(code.startsWith("+") ? "Pressed" : "Released")
                      + ";volume="+code.substring(1)+";|";
        if (!RunnerJNILib.events.equals(expected)) throw new AssertionError(RunnerJNILib.events);
        System.out.println("PASS volume down/up, chords, repeats, unrelated keys and disable/re-enable");
    }
}'''


def build_bridge(source, work, jdk, sdk, build_tools):
    javac = jdk / 'bin' / ('javac.exe' if os.name == 'nt' else 'javac')
    java = javac.with_name('java.exe' if os.name == 'nt' else 'java')
    jar = sdk / 'platforms/android-36/android.jar'
    libs, classes, tests = work / 'api', work / 'bridge', work / 'test'
    for folder in (libs, classes, tests):
        folder.mkdir(parents=True, exist_ok=True)

    def write(name, code):
        package, _, cls = name.rpartition('.')
        path = work / 'src' / (name.replace('.', '/') + '.java')
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f'package {package};\n' + code, encoding='utf-8')
        return path

    def compile_to(dest, classpath, inputs):
        subprocess.run([javac, '-encoding', 'UTF-8', '-source', '8', '-target', '8', '-g:none',
                        '-classpath', os.pathsep.join(map(str, classpath)), '-d', dest, *inputs], check=True)

    compile_to(libs, [jar], [write(name, src) for name, src in API.items()])
    sources = []
    for name in ('YYExtra', 'NTTEUpdater', 'NTTEUpdatePolicy'):
        code = (source / (name + '.java')).read_text('utf-8-sig')
        body = code.removeprefix('package ${YYAndroidPackageName};').replace('${YYAndroidPackageName}', PACKAGE)
        sources.append(write(PACKAGE + '.' + name, body))
    compile_to(classes, [libs, jar], sources)
    key_event = write('android.view.KeyEvent', '''public class KeyEvent {
        private int count;
        public KeyEvent(int repeat) {count=repeat;}
        public int getRepeatCount() {return count;}
    }''')
    compile_to(tests, [classes, libs, jar], [key_event, write(PACKAGE + '.VolumeTest', TEST)])
    subprocess.run([java, '-ea', '-cp', os.pathsep.join(map(str, (tests, classes, libs, jar))),
                    PACKAGE + '.VolumeTest'], check=True)
    inputs = sorted(classes.rglob('*.class'))
    if not all(re.fullmatch(r'(YYExtra|NTTEUpdater|NTTEUpdatePolicy)(\$\w+)*\.class', f.name) for f in inputs):
        raise ValueError('Unexpected class in the extension output')
    subprocess.run([java, '-cp', build_tools / 'lib/d8.jar', 'com.android.tools.r8.D8',
                    '--min-api', '21', '--release', '--lib', jar, '--classpath', libs,
                    '--output', work, *inputs], check=True)
    dex = work / 'classes.dex'
    dump = subprocess.check_output([build_tools / ('dexdump.exe' if os.name == 'nt' else 'dexdump'),
                                    '-d', dex], encoding='utf-8', errors='replace')
    descriptors = set(re.findall(r"Class descriptor\s*: '([^']+)'", dump))
    expected = {'L' + f.relative_to(classes).with_suffix('').as_posix() + ';' for f in inputs}
    if descriptors != expected:
        raise ValueError(f'Unexpected DEX class list: {descriptors ^ expected}')
    for method in ['SetVolumeControl:(D)D', 'onKeyDown:(ILandroid/view/KeyEvent;)Z',
                   'onKeyUp:(ILandroid/view/KeyEvent;)Z', 'volumeEvent:(IZI)Z']:
        if PACKAGE + '.YYExtra.' + method not in dump:
            raise ValueError('Missing extension method: ' + method)
    return dex.read_bytes()
