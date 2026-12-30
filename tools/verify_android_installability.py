#!/usr/bin/env python3
"""Verify a final NTTE Android APK before release."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
from zipfile import ZIP_STORED, ZipFile

PACKAGE = "com.arkintide.nuclearthronentte"
VERSION_NAME = "2.1.13"
VERSION_CODE = 3000119
MIN_SDK = 21
TARGET_SDK = 36
CERTIFICATE_SHA256 = "bbf4736b3ccdbc822ffd46d148780a05fec6a20a19d00f67afc3808f596bbe81"
NATIVE_PATHS = {
    "arm64-v8a": "lib/arm64-v8a/libyoyo.so",
    "armeabi-v7a": "lib/armeabi-v7a/libyoyo.so",
}


def tool(build_tools, name, *args, java=None):
    path = build_tools / name
    if os.name == "nt" and name == "apksigner":
        jar = build_tools / "lib/apksigner.jar"
        java_home = os.environ.get("JAVA_HOME")
        java_executable = Path(java) if java else (
            Path(java_home) / "bin/java.exe" if java_home else None
        )
        java_executable = (
            java_executable if java_executable and java_executable.is_file()
            else shutil.which("java")
        )
        if not jar.is_file() or not java_executable:
            raise ValueError("Windows verification requires Java and build-tools/lib/apksigner.jar")
        command = [str(java_executable), "-jar", str(jar), *map(str, args)]
    else:
        if os.name == "nt" and not path.exists() and (build_tools / (name + ".exe")).is_file():
            path = build_tools / (name + ".exe")
        command = [str(path), *map(str, args)]
    return subprocess.run(
        command,
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    ).stdout


def apk_entry_data_offset(apk, entry):
    apk.seek(entry.header_offset)
    header = apk.read(30)
    if len(header) != 30 or header[:4] != b"PK\x03\x04":
        raise ValueError(f"Invalid local ZIP header for {entry.filename}")
    name_size, extra_size = struct.unpack_from("<HH", header, 26)
    return entry.header_offset + 30 + name_size + extra_size


def elf_load_alignments(data):
    if data[:4] != b"\x7fELF" or data[5] != 1:
        raise ValueError("Expected a little-endian ELF native library")
    if data[4] == 2:
        phoff = struct.unpack_from("<Q", data, 32)[0]
        entry_size, count = struct.unpack_from("<HH", data, 54)
        headers = [
            struct.unpack_from("<IIQQQQQQ", data, phoff + index * entry_size)
            for index in range(count)
        ]
    elif data[4] == 1:
        phoff = struct.unpack_from("<I", data, 28)[0]
        entry_size, count = struct.unpack_from("<HH", data, 42)
        headers = [
            struct.unpack_from("<IIIIIIII", data, phoff + index * entry_size)
            for index in range(count)
        ]
    else:
        raise ValueError("Unsupported ELF class")
    alignments = [header[-1] for header in headers if header[0] == 1]
    if not alignments:
        raise ValueError("Native library has no PT_LOAD segments")
    return alignments


def verify(apk_path, build_tools, java=None):
    apk_path = apk_path.resolve(strict=True)
    aligned = tool(build_tools, "zipalign", "-c", "-v", "4", apk_path, java=java)
    if "Verification succesful" not in aligned:
        raise ValueError("zipalign did not verify the complete APK")

    signature = tool(
        build_tools, "apksigner", "verify", "--verbose", "--print-certs", apk_path, java=java
    )
    if "Verified using v1 scheme (JAR signing): true" not in signature:
        raise ValueError("The APK v1 signature did not verify")
    if "Verified using v2 scheme (APK Signature Scheme v2): true" not in signature:
        raise ValueError("The APK v2 signature did not verify")
    certificate = re.findall(
        r"Signer #1 certificate SHA-256 digest: ([0-9a-fA-F]+)", signature
    )
    if certificate != [CERTIFICATE_SHA256]:
        raise ValueError("The APK signing identity differs from the retained identity")

    badging = tool(build_tools, "aapt", "dump", "badging", apk_path, java=java)
    metadata = {
        "package": re.search(r"package: name='([^']+)'", badging).group(1),
        "version_name": re.search(r"versionName='([^']+)'", badging).group(1),
        "version_code": int(re.search(r"versionCode='(\d+)'", badging).group(1)),
        "min_sdk": int(re.search(r"sdkVersion:'(\d+)'", badging).group(1)),
        "target_sdk": int(re.search(r"targetSdkVersion:'(\d+)'", badging).group(1)),
    }
    if metadata != {
        "package": PACKAGE,
        "version_name": VERSION_NAME,
        "version_code": VERSION_CODE,
        "min_sdk": MIN_SDK,
        "target_sdk": TARGET_SDK,
    }:
        raise ValueError(f"Unexpected Android package metadata: {metadata}")

    manifest = tool(build_tools, "aapt", "dump", "xmltree", apk_path, "AndroidManifest.xml", java=java)
    if "android:screenOrientation(0x0101001e)=(type 0x10)0x6" not in manifest:
        raise ValueError("The Android game activity must remain landscape")

    app_meta = manifest.split('E: application', 1)[1].split('E: activity', 1)[0]
    for name, expected in [('YYNumExtensionClasses', '(type 0x10)0x1'),
                           ('YYExtensionClass0', '"YYExtra"')]:
        entries = [row for row in app_meta.split('E: meta-data') if '="' + name + '"' in row]
        if len(entries) != 1 or 'android:value(0x01010024)=' + expected not in entries[0]:
            raise ValueError(f'Invalid Android application extension metadata: {name}')
    with ZipFile(apk_path) as archive:
        vm = archive.read('assets/game.droid')
        dex = archive.read('classes2.dex')
        prefs = archive.read('assets/options.ini')
        if b'YYExtensionClass0=YYExtra' not in prefs or b'YYNumExtensionClasses=1' not in prefs:
            raise ValueError('YYExtra missing from Android preferences')
        for label in (b'SetVolumeControl', b'volumeButtonPressed', b'volumeButtonReleased'):
            if label not in vm or label not in dex:
                raise ValueError(f'Volume key event bridge incomplete: {label}')
        if any(s not in dex for s in (('L' + PACKAGE.replace('.', '/') + '/YYExtra;').encode(),
                                      b'onKeyDown', b'onKeyUp', b'CreateAsynEventWithDSMap')):
            raise ValueError('Android volume key handlers missing')
        if b'os_set_orientation_lock' not in vm:
            raise ValueError('Startup orientation call missing')

    stored_entries = 0
    native_hashes = {}
    with ZipFile(apk_path) as archive, apk_path.open("rb") as source:
        if archive.testzip() is not None:
            raise ValueError("The APK ZIP integrity check failed")
        for entry in archive.infolist():
            if entry.is_dir():
                continue
            data_offset = apk_entry_data_offset(source, entry)
            if entry.compress_type == ZIP_STORED:
                if data_offset % 4:
                    raise ValueError(f"Unaligned stored APK entry: {entry.filename}")
                stored_entries += 1
            for abi, native_path in NATIVE_PATHS.items():
                if entry.filename != native_path:
                    continue
                if data_offset % 16384:
                    raise ValueError(f"{abi} library is not 16 KB ZIP aligned")
                data = archive.read(entry)
                required_alignment = 16384 if abi == "arm64-v8a" else 4096
                if min(elf_load_alignments(data)) < required_alignment:
                    raise ValueError(f"{abi} ELF segments are not page aligned")
                native_hashes[abi] = hashlib.sha256(data).hexdigest()

    if set(native_hashes) != set(NATIVE_PATHS):
        raise ValueError("The APK must contain both supported native libraries")
    with apk_path.open("rb") as source:
        package_hash = hashlib.file_digest(source, "sha256").hexdigest()
    return {
        "status": "PASS",
        **metadata,
        "certificate_sha256": CERTIFICATE_SHA256,
        "signature_v1_verified": True,
        "signature_v2_verified": True,
        "zip_integrity_verified": True,
        "zip_alignment_verified": True,
        "stored_entries_checked": stored_entries,
        "volume_bridge_sha256": hashlib.sha256(dex).hexdigest(),
        "gameplay_orientation": "landscape",
        "native_libraries_16kb_aligned": True,
        "native_library_sha256": native_hashes,
        "package_sha256": package_hash,
        "device_tested": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("apk", type=Path)
    parser.add_argument(
        "--build-tools",
        type=Path,
        required=True,
        help="Android SDK build-tools directory containing zipalign, apksigner, and aapt",
    )
    parser.add_argument("--java", type=Path, help="Java executable when JAVA_HOME is unset on Windows")
    args = parser.parse_args()
    print(json.dumps(verify(args.apk, args.build_tools, java=args.java), indent=2))


if __name__ == "__main__":
    main()
