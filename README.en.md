# Nuclear Throne: NTTE + Uncharted Frontier — Mobile Port

[Simplified Chinese](README.md) | [English](README.en.md)

Android/iOS source for NTTE with **Uncharted Frontier (NTUF) 1.0.3.3**, Undergrowth, Details+ and Simplified Chinese support. Current version **2.1.13**, internal build **119**.

See the [2.1.13 release notes](docs/RELEASE-2.1.13.md) for package checksums. Verify the IPA before re-signing it. GitHub hosts text source and release notes.

## What changed

- Android and iOS start in landscape. iOS keeps the existing rotation handling for system alerts.
- Breaking the Big Fish skull in 1-3 drops exactly one Bone, regardless of prior donations. Summoning Big Fish does not give an extra Bone.
- With Volume Controls enabled during Android touch gameplay, **Volume Up swaps weapons** and **Volume Down uses the active ability**. Holding a key no longer repeats a toggle. Pausing or switching the option off restores system volume control.
- Reduced touch polling, controller remapping and collision checks for aim assist and the skull.

## Previous fixes in 2.1.12

The Crown of Storms now has a transparent background in the Custom mode crown picker. The crown, lightning and base keep their original colors, size and position. The locked silhouette is unchanged.

## Previous fixes in 2.1.11

Robot’s reboot screen now restores both YES and NO when continuing a saved run after closing the game. The Parrot and Bubbles portraits align with their preference labels. Bubbles uses “一键切换发射泡泡” in Simplified Chinese and “ONE-TAP BUBBLE TOGGLE” in all other languages.

Bubbles keeps the desktop recoil across consecutive movement updates. Enable the character preference to use the ability without firing a weapon. This build also corrects Android APK alignment, iOS alert rotation and landscape proportions.

## Source and building

`project/` is the accepted common source, `platforms/android/` holds Android text
overlays, and `frontier20/` holds adapters, offline dependencies, localization and
upstream text references. Artwork, audio, fonts, icons, commercial Runners, compiled
extensions and installers are absent from Git and must be obtained separately.
See [building](docs/BUILDING.en.md), [source policy](docs/SOURCE_ONLY.md) and
[source restoration](frontier20/SOURCE_REPRODUCTION.md).

[License](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md) are retained.
This is an unofficial port. Previous releases include [2.1.12](docs/RELEASE-2.1.12.md) · [2.1.11](docs/RELEASE-2.1.11.md) · [2.1.10](docs/RELEASE-2.1.10.md), [2.1.9](docs/RELEASE-2.1.9.md), [2.1.7](docs/RELEASE-2.1.7.md), [2.0.2](docs/RELEASE-2.0.2.md),
[2.0.0](docs/RELEASE-2.0.0.md).
