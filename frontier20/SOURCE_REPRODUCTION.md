# Frontier source reproduction

## Current 2.1.10 / build 115 source

Use the accepted root `project/` and Android overlay. The Frontier mobile compiler scales generic `motion_add` calls to match the mobile frame step. To preserve Bubbles’ desktop NTUF recoil impulse, run `python frontier20/tools/bubbles_recoil_parity.py /path/to/generated/project` after generating Frontier scripts and before compiling. The patch changes only Bubbles’ `motion_add(gunangle, -3)` call, is idempotent, and fails if the expected call shape changes. Run `python frontier20/tools/test_bubbles_recoil_parity.py` to verify that the Bubbles impulse remains native while other movement calls stay scaled. Android versionCode is 3000115, iOS build is 115, and the save protocol remains 3004.
## 2.1.9 / build 114 source

Use this release's root `project/` and Android overlay. For a full local build with the separately obtained `blood.mod.gml` and Pillow, run `python frontier20/tools/blood_sprites.py /path/to/blood.mod.gml /path/to/project` after restoring the other game and mod assets. The Android versionCode is 3000114, iOS build is 114, and the save protocol remains 3004.

## Current 2.1.8 / build 113 source

Use the accepted root `project/` and Android `platforms/android/` overlay from the
`2.1.8` tag. Android versionCode is 3000113, iOS build is 113, and the save
protocol remains 3004. The four changes target the Lair manhole, Jock's rocket
attack, Robot's reboot choices after continuing a save, and room-clear checks.
See the [release notes](../docs/RELEASE-2.1.8.md) and [validation](../docs/VALIDATION.en.md).

## 2.1.7 / build 112 source

Use the accepted root `project/` and Android `platforms/android/` overlay for this version.
The Android versionCode is 3000112, iOS build is 112, and the save protocol remains 3004.
See [source baseline](../docs/SOURCE_BASELINE.json) and [validation](../docs/VALIDATION.en.md).
On a verified 2.1.6 base, use `native/crown-access-20261127.patch` and
`native/crystal-spider-descent-20261127.patch` from the staging root, then run
`tools/version217.py` to update the platform metadata. The sections below document older releases.

## Current 2.1.6 / build 111 source

Use the accepted root `project/` and Android `platforms/android/` overlay for this version.
Apply the 2026-11-27 native patches after the 2.1.5 hooks when rebuilding from the previous source.
The Android versionCode is 3000111, iOS build is 111, and the save protocol remains 3004.
See [source baseline](../docs/SOURCE_BASELINE.json) and [validation](../docs/VALIDATION.en.md).
The 2.1.5 sections below document the prior release.

## Current 2.1.5 / build 110 source

The accepted root `project/` now represents 2.1.5. Its display/updater/platform
versions are 2.1.5; Android versionCode is 3000110 and iOS build is 110.
The Android text overlay's option version is also 2.1.5, so preparing Android
cannot restore the prior version metadata. GAME_BUILD/save protocol remains 3004.
The source baseline and validation are recorded in `docs/SOURCE_BASELINE.json`
and `docs/validation/2.1.5-development-regression.json`. The new custom-character
and Skeleton changes are kept in the accepted project and its small maintained
text patches. The normal unlock report remains unresolved, not claimed fixed.
Private packaging/signing hosts, assets and native runners remain external;
the published 2.1.5 packaging interface documents their required layout and does
not make them part of a source-only checkout or claim phone/Xcode validation.

## Preserved source and historical reproduction notes

The root `project/` is the exact accepted generated game source and resource
declarations. This directory preserves the native adapters, offline compiler,
localization, importer, dependency/source inventory and text-only original
development snapshot. Game artwork, audio, fonts, icons, commercial runners,
compiled game data and installation packages are absent.

Obtain the required game and MOD assets separately from their authors or other
authorized sources. Original NTUF 1.0.3.3 archive SHA256:
`921cec16f63ed36c95ef97ed5bdd644e142a209965f430b9e0cf47500adcfeea`.
Uncharted Frontier: <https://wigglercola.itch.io/uncharted-frontier>.
The library source/blob inventory is in `dependencies/library-downloads.json`.
No online auto-loader is required; the obsolete credential-bearing loader is
intentionally excluded.

Several upstream GML source files contain encoded PNG images. To retain their
logic without distributing that artwork, `.source.json` files preserve valid
code fragments and the original file/media hashes. No GML placeholder is used.
Use your own exact author archive and dependency source files to reconstruct
these reference inputs in a separate ignored local working directory:

```sh
python frontier20/tools/restore_source_inputs.py \
  --frontier-archive /path/to/Frontier-1.0.3.3.zip \
  --dependency-inputs /path/to/authorized/library/source \
  --output /path/to/private-local-source
```

The helper checks the original file hash, every code segment, each encoded
image hash and decoded PNG hash, and the complete reconstructed bytes. It does
not download anything, execute a MOD, access credentials or modify the tracked
project. Keep the reconstructed image-bearing sources outside public Git.

For author-source regeneration, create a private working copy of `frontier20`,
restore the omitted source/media from your own inputs, and give the importer
and compiler the sibling `project/` expected by their relative layout. The
accepted generated GML remains available in the public root project regardless
of whether the upstream references are restored. A source-only checkout cannot
compile a complete game until all referenced media and native dependencies have
been obtained separately. Host-specific packaging/signing scripts and SDK
caches are not part of the public source payload.

The historical source snapshot describes an earlier local 2.0 build. It is not
current acceptance and does not include its binaries or installer files.
Current validation is the root `docs/VALIDATION.md` and source-baseline record.

The Storm Crown menu art is derived from the separately obtained upstream
`Sprites/Crowns/sprCrownStormsIcon.png`. After restoring upstream media, run
`frontier20/tools/generate_frontier_menu_art.py` with Pillow available. It
regenerates the unchanged unlocked icon and a locked silhouette from the transparent
`Sprites/Crowns/sprCrownStormsIdle.png` alpha enlarged nearest2x, using the tracked
resource template; `--check` verifies the resulting PNG hashes without writing.

For 2.1.4, the game display/updater/tag use `2.1.4` and internal build 109;
GAME_BUILD/save protocol remains 3004. The common accepted project retains the
canonical `2.1.4` platform option declarations. Delivery compiler copies retain
the iOS/Android platform version `2.1.4`; the public Android overlay includes
its version option and bootstrap adjustment. The iOS package has build 109 and
requires the user's own re-signing. Private host packaging/signing machinery is
not published and should not be inferred from the common option declarations.

The current Chinese source inputs are `localization/phrases.zh-CN.tsv`,
`localization/settings.zh-CN.tsv` and `localization/surgery.zh-CN.tsv`, together
with localization coverage/inventory JSON. TSV files are plain UTF-8 source and
must not be omitted when regenerating localization or auditing the checkout.

For2.1.3, `tools/fr_perf213_hooks.py` regenerates the exact inherited Alarm
event table from the accepted object declarations and installs the CPU timing,
fusion-ray candidate pruning and normal-menu spiral sampling hooks. Its native
fixture compares precise masks with the unpruned oracle, including fractional
coordinates, flipped scales and destroyed target IDs. Processing headroom
measures the CPU interval from Begin Step through the controller GUI End;
it does not measure GPU presentation or certify phone frame rates.

The historical boss-art supplement also preserves text-only supplemental boss artwork manifests and resource declarations under `generated-assets/boss-art204/`. Image bytes remain excluded. Restore the separately authorized upstream artwork before regenerating these resources. These reference manifests do not establish current build acceptance.

The narrow supplement is regenerated after restoring the original Frontier
archive media and native target sprite declarations:

```sh
python frontier20/tools/fr_boss_art204_hooks.py --emit /path/to/private/staging/project
python frontier20/tools/fr_boss_art204_hooks.py --apply /path/to/private/staging/project
```

The maintained stage builder emits this supplement immediately before applying
its boss artwork hook. It verifies the frozen original-media inventory, authored
RGBA and native target origins, then generates only the 15 missing sprites and
30 aliases. Do not run a full asset reimport or alter baseline manifest counts
to reproduce this supplement. The supplemental manifest, verification JSON and
resource declarations are text references; all PNG files for these 15 authored sprites remain excluded
from the public source payload.

Current2.1.4 maintains the narrow content/UI repair installer and native test sources.
Do not rerun the historical full-stage importer over an accepted maintained project.

For2.1.4, the narrow installer is `tools/install214.py`. It installs the
current crash, query-performance, melee-control, measured-menu and touch-movement
helpers into a maintained project; it is not a substitute for restoring media.
Current development review names37 explicit same-VM native cases and binds the
actual Python test log. These desktop checks do not certify physical phone FPS.
