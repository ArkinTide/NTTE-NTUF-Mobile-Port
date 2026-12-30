#!/usr/bin/env python3
"""Patch the retained NTTE iOS runner so LiveContainer alerts can rotate."""

import argparse
from copy import copy
import hashlib
import json
from pathlib import Path
import plistlib
from uuid import uuid4
from zipfile import ZipFile


RUNNER_SHA256 = "95371eafb06cb2744a342d34f103c13d975bacdbc81e96e4078f2bb96df62efd"
DELEGATE_OFFSET = 0x38DEEC
ORIGINAL_PREFIX = bytes.fromhex(
    "68 2f 00 d0 08 61 0d 91 00 01 40 f9 40 00 00 b4 59 59 0e 14 c0 03 80 52"
)
RETURN_ALL_BRANCH = bytes.fromhex("05 00 00 14")
ORIENTATIONS = [
    "UIInterfaceOrientationLandscapeLeft",
    "UIInterfaceOrientationLandscapeRight",
    "UIInterfaceOrientationPortrait",
    "UIInterfaceOrientationPortraitUpsideDown",
]


def apply(native, plist, options, game):
    if b"OrientLandscape=True" not in options or b"OrientLandscapeFlipped=True" not in options:
        raise ValueError("The compiled game must allow both landscape orientations.")
    if b"OrientPortrait=True" in options or b"OrientPortraitFlipped=True" in options:
        raise ValueError("The compiled game must remain landscape only.")
    if b"gml_Script_scr_display_landscape_aspect_ratio" not in game:
        raise ValueError("Rebuild the game with the iOS landscape aspect ratio fix first.")

    offset = DELEGATE_OFFSET
    old = native[offset:offset + len(ORIGINAL_PREFIX)]
    if hashlib.sha256(native).hexdigest() == RUNNER_SHA256:
        if old != ORIGINAL_PREFIX:
            raise ValueError("The retained runner delegate does not match its reviewed instructions.")
    elif old[:len(RETURN_ALL_BRANCH)] == RETURN_ALL_BRANCH:
        reconstructed = native[:offset] + ORIGINAL_PREFIX[:len(RETURN_ALL_BRANCH)] + native[offset + 4:]
        if hashlib.sha256(reconstructed).hexdigest() != RUNNER_SHA256:
            raise ValueError("The patched runner does not match the reviewed iOS executable.")
    else:
        raise ValueError("The iOS runner has an unreviewed executable hash.")

    plist.pop("UIInterfaceOrientations", None)
    # Prefer landscape on launch. Keep the delegate and system alert masks compatible.
    for key in ("UIInterfaceOrientation", "UIInterfaceOrientation~ipad"):
        plist[key] = "UIInterfaceOrientationLandscapeRight"
    for key in ("UISupportedInterfaceOrientations", "UISupportedInterfaceOrientations~ipad"):
        plist[key] = ORIENTATIONS.copy()
    patched = native[:offset] + RETURN_ALL_BRANCH + native[offset + 4:]
    return patched


def sha256(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def fix_ipa(source_path, output_path):
    source_path = source_path.resolve(strict=True)
    output_path = output_path.resolve()
    if source_path == output_path or output_path.exists():
        raise FileExistsError("Choose a new output IPA path.")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    temporary = output_path.with_name(f".{output_path.name}.{uuid4().hex}.tmp")
    try:
        with ZipFile(source_path) as source:
            names = source.namelist()
            if len(names) != len(set(names)) or source.testzip() is not None:
                raise ValueError("The source IPA has duplicate or corrupt ZIP entries.")
            plist_name, = (
                name for name in names
                if name.startswith("Payload/") and name.endswith(".app/Info.plist")
                and name.count("/") == 2
            )
            app = plist_name.removesuffix("Info.plist")
            if any(name.startswith(app + "_CodeSignature/") or
                   name == app + "embedded.mobileprovision" for name in names):
                raise ValueError("Use an unsigned IPA before applying the orientation fix.")
            plist = plistlib.loads(source.read(plist_name))
            if plist.get("CFBundleIdentifier") != "com.arkintide.nuclearthronentte":
                raise ValueError("The IPA does not contain the NTTE application.")
            options_name = app + "games/options.ini"
            game_name = app + "games/game.ios"
            native_name = app + plist["CFBundleExecutable"]
            original_native = source.read(native_name)
            native = apply(original_native, plist, source.read(options_name), source.read(game_name))
            changed = {
                plist_name: plistlib.dumps(plist, fmt=plistlib.FMT_BINARY, sort_keys=False),
                native_name: native,
            }
            original_hashes = {
                entry.filename: hashlib.sha256(source.read(entry)).hexdigest()
                for entry in source.infolist()
            }
            with ZipFile(temporary, "x") as output:
                output.comment = source.comment
                for entry in source.infolist():
                    data = changed.get(entry.filename)
                    if data is None:
                        data = source.read(entry)
                    output.writestr(copy(entry), data, compresslevel=6)

        with ZipFile(temporary) as result:
            if result.testzip() is not None or result.namelist() != names:
                raise ValueError("The patched IPA failed ZIP integrity verification.")
            changed_names = [
                name for name in names
                if hashlib.sha256(result.read(name)).hexdigest() != original_hashes[name]
            ]
            if not set(changed_names) <= {plist_name, native_name}:
                raise ValueError("The patched IPA contains unexpected changes.")
            checked_plist = plistlib.loads(result.read(plist_name))
            if checked_plist.get("UISupportedInterfaceOrientations") != ORIENTATIONS:
                raise ValueError("The iPhone orientation declaration did not persist.")
            if checked_plist.get("UISupportedInterfaceOrientations~ipad") != ORIENTATIONS:
                raise ValueError("The iPad orientation declaration did not persist.")
            if "UIInterfaceOrientations" in checked_plist:
                raise ValueError("The runner orientation override was not removed.")
            if result.read(native_name)[DELEGATE_OFFSET:DELEGATE_OFFSET + 4] != RETURN_ALL_BRANCH:
                raise ValueError("The application orientation callback did not persist.")
            runner_hash = hashlib.sha256(result.read(native_name)).hexdigest()
            game_hash = hashlib.sha256(result.read(game_name)).hexdigest()
        temporary.replace(output_path)
    finally:
        temporary.unlink(missing_ok=True)
    return {
        "output": str(output_path),
        "sha256": sha256(output_path),
        "bundle_identifier": "com.arkintide.nuclearthronentte",
        "changed_entries": [plist_name, native_name],
        "game_sha256": game_hash,
        "native_sha256": runner_hash,
        "zip_integrity_verified": True,
        "requires_resigning": True,
        "device_tested": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("unsigned_ipa", type=Path)
    parser.add_argument("output_ipa", type=Path)
    args = parser.parse_args()
    print(json.dumps(fix_ipa(args.unsigned_ipa, args.output_ipa), indent=2))


if __name__ == "__main__":
    main()
