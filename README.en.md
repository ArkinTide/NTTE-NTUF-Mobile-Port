# Nuclear Throne: NTTE + Uncharted Frontier — Mobile Port

[Simplified Chinese](README.md) | [English](README.en.md)

Android/iOS source for NTTE with **Uncharted Frontier (NTUF) 1.0.3.3**, Undergrowth, Details+ and Simplified Chinese support. Current version **2.1.12**, internal build **118**.

The maintainer publishes mobile packages in the [existing MEGA folder](https://mega.nz/folder/PfIDSaSZ#ZcRokP34or9J0JofsIgrEA). Check each download against the SHA-256 values in the [2.1.12 notes](docs/RELEASE-2.1.12.md) before re-signing the IPA. GitHub hosts the text source and release notes.

## What changed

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
This is an unofficial port. Previous releases include [2.1.11](docs/RELEASE-2.1.11.md) · [2.1.10](docs/RELEASE-2.1.10.md), [2.1.9](docs/RELEASE-2.1.9.md), [2.1.7](docs/RELEASE-2.1.7.md), [2.0.2](docs/RELEASE-2.0.2.md),
[2.0.0](docs/RELEASE-2.0.0.md).
