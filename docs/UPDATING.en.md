# Game updates

[简体中文](UPDATING.md) | [English](UPDATING.en.md) | [Home](../README.en.md)

## 2.1.8 / build 113

Android versionCode is 3000113 and iOS build is 113. The save protocol
remains 3004. See the [2.1.8 release notes](RELEASE-2.1.8.md).

## 2.1.7 / build 112

Seven selected Windows VM cases passed. See the [2.1.7 release notes](RELEASE-2.1.7.md).

## 2.1.6 / build 111

Seven selected Windows VM cases passed. See the [2.1.6 release notes](RELEASE-2.1.6.md).

## 2.1.5 build 110 version

Display, updater, platform versions and the official tag use `2.1.5`, internal
build 110 (Android versionCode 3000110; iOS build 110). This release uses the
current tested VM and fresh platform data; GAME_BUILD/save protocol stays 3004.
See [2.1.5 changes and the unresolved unlock report](RELEASE-2.1.5.md).
The existing MEGA folder and application/signing identity remain unchanged.

## 2.1.4 build109 version

Game display, updater, platform versions and official tag use `2.1.4`, internal
build 109. This release uses a newly compiled and verified VM, unlike the prior
2.0.0 metadata-only normalization. GAME_BUILD/save protocol remains 3004.

## 2.1.3 build108 version

Game display, updater, platform versions and official tag use `2.1.3`, internal
build 108. This release uses a newly compiled and verified VM, unlike the prior
2.0.0 metadata-only normalization. GAME_BUILD/save protocol remains 3004.

## 2.1.2 build107 version

Game display, updater, platform versions and official tag use `2.1.2`, internal
build 107. This release uses a newly compiled and verified VM, unlike the prior
2.0.0 metadata-only normalization. GAME_BUILD/save protocol remains 3004.

## 2.1.1 build106 version

Game display, updater, platform versions and official tag use `2.1.1`, internal
build 106. This release uses a newly compiled and verified VM, unlike the prior
2.0.0 metadata-only normalization. GAME_BUILD/save protocol remains 3004.

## 2.1.0 build105 version

Game display, updater, platform versions and official tag use `2.1.0`, internal
build 105. This release uses a newly compiled and verified VM, unlike the prior
2.0.0 metadata-only normalization. GAME_BUILD/save protocol remains 3004.

## 2.0.5 build103 version

Game display, updater, platform versions and official tag use `2.0.5`, internal
build 103. This release uses a newly compiled and verified VM, unlike the prior
2.0.0 metadata-only normalization. GAME_BUILD/save protocol remains 3004.

## 2.0.4 build102 version

Game display, updater, platform versions and official tag use `2.0.4`, internal
build 102. This release uses a newly compiled and verified VM, unlike the prior
2.0.0 metadata-only normalization. GAME_BUILD/save protocol remains 3004.

## 2.0.4 version

Game display, updater, platform versions and official tag use `2.0.4`, internal
build 100. This release uses a newly compiled and verified VM, unlike the prior
2.0.0 metadata-only normalization. GAME_BUILD/save protocol remains 3004.

## 2.0.3 version

Game display, updater, platform versions and official tag use `2.0.3`, internal
build 99. This release uses a newly compiled and verified VM, unlike the prior
2.0.0 metadata-only normalization. GAME_BUILD/save protocol remains 3004.

## 2.0.2 version

Game display, updater, platform versions and official tag use `2.0.2`, internal
build 98. This release uses a newly compiled and verified VM, unlike the prior
2.0.0 metadata-only normalization. GAME_BUILD/save protocol remains 3004.

## 2.0.1 version

Game display, updater, platform versions and official tag use `2.0.1`, internal
build 97. This release uses a newly compiled and verified VM, unlike the prior
2.0.0 metadata-only normalization. GAME_BUILD/save protocol remains 3004.

## 2.0.0 version and provenance

Platform versions and the official release tag use three-component `2.0.0`,
which the updater recognizes. The game corner keeps shorthand `2.0` and
settings show installed version `2.0.0`. This normalization changes platform
version metadata only; internal build remains 96. VM, assets and native
libraries keep the verified game bytes. The 88 selected regressions and 94
Python checks belong to that same VM; a separate provenance check establishes
that no other package content changed.


## Downloads and installation

Installers are distributed through the [MEGA folder](https://mega.nz/folder/PfIDSaSZ#ZcRokP34or9J0JofsIgrEA). GitHub Releases provide release notes and asset-free text source, with no installer attachments.

The updater in 1.2.0 and older depends on GitHub assets and may report an unpublished installer. Download the current version manually from the folder above. Starting with 1.2.1, version checks still use stable GitHub tags, while the download action opens the fixed MEGA folder instead of promising an in-game APK download.

Install Android updates over the existing app to retain saves. iOS requires signing or re-signing the IPA. A folder URL has no single-file size, digest, or direct APK endpoint, so it is never passed to the native APK downloader.

## Checking for updates

The idle main menu checks once about 5 seconds after startup. Manual checks are available at **Settings → NT:TE → Updates**. Offline requests, timeouts, and rate limits do not block startup, and gameplay is not interrupted. Version components are compared numerically; drafts, prereleases, and downgrades are rejected. Only the fixed download page is recognized from release notes.

## Publishing policy

Current version: **2.1.7**, internal build112 (Android versionCode 3000112, iOS build 112), integrating Uncharted Frontier (NTUF) 1.0.3.3. The repository is renamed to `NTTE-NTUF-Mobile-Port`; the old GitHub address redirects, and the fixed MEGA folder is retained. Subsequent fixes increment 0.0.1. Version 1.0.4 and subsequent 1.0.x retain original NTTE content. Keep the save-format `GAME_BUILD` unchanged.

Synchronize game, updater, and platform versions and complete validation. Before publishing, run `python tools/audit_source_only.py --index` and `--history`. Never upload artwork, audio, fonts, runtimes, installers, signing data, or personal saves to Git. Publish the official version tag and bilingual notes with the same MEGA link and third-party credits.
