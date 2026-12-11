"""Update NTTE + NTUF 2.1.7 to 2.1.8 without changing the save protocol."""
import argparse
from pathlib import Path


ANDROID_VERSION = ('"option_android_version": "2.1.7"', '"option_android_version": "2.1.8"')
GAME_FILES = {
    "objects/UberCont/Create_0.gml": [
        ('#macro GAME_VERSION "2.1.7"', '#macro GAME_VERSION "2.1.8"'),
    ],
    "scripts/scrNTTEUpdate/scrNTTEUpdate.gml": [
        ("#macro NTTE_RELEASE_NUMBER 112", "#macro NTTE_RELEASE_NUMBER 113"),
        ('#macro NTTE_RELEASE_TAG "2.1.7"', '#macro NTTE_RELEASE_TAG "2.1.8"'),
        ('#macro NTTE_RELEASE_VERSION "2.1.7"', '#macro NTTE_RELEASE_VERSION "2.1.8"'),
    ],
    "options/android/options_android.yy": [ANDROID_VERSION],
    "options/ios/options_ios.yy": [
        ('"option_ios_version": "2.1.7"', '"option_ios_version": "2.1.8"'),
        ('"option_ios_build_number": 112', '"option_ios_build_number": 113'),
    ],
    "options/windows/options_windows.yy": [
        ('"option_windows_version": "2.1.7.0"', '"option_windows_version": "2.1.8.0"'),
    ],
}


def update(project: Path, android_overlay: Path | None) -> None:
    files = {project / name: replacements for name, replacements in GAME_FILES.items()}
    if android_overlay is not None:
        files[android_overlay / "options/android/options_android.yy"] = [ANDROID_VERSION]

    changed = {}
    for path, replacements in files.items():
        original = result = path.read_bytes()
        for old, new in replacements:
            before, after = old.encode(), new.encode()
            counts = (result.count(before), result.count(after))
            if counts == (0, 1):
                continue
            if counts != (1, 0):
                raise ValueError(f"Unexpected version field in {path}: {old}")
            result = result.replace(before, after)
        if result != original:
            changed[path] = result

    for path, contents in changed.items():
        path.write_bytes(contents)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--android-overlay", type=Path)
    args = parser.parse_args()
    update(args.project, args.android_overlay)
