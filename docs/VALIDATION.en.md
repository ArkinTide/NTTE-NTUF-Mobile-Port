# Validation notes

## 2.1.10 · build 115

The freshly compiled 2.1.10 Windows VM passed 13 selected regression cases. A focused source regression verified that Bubbles keeps the desktop `motion_add(gunangle, -3)` impulse while other scaled movement calls remain wrapped. Android and iOS packages passed structural/version checks. No physical device test or native Xcode compilation was performed.

## 2.1.9 · build 114

The Windows VM exercised both touch movement modes, both settings' defaults and saved values, the hit effects, effect limits, and room cleanup. Android and iOS packages passed structural and version checks. No phones were tested.

[简体中文](VALIDATION.md) | [English](VALIDATION.en.md) | [Home](../README.en.md)

## 2.1.8 / build 113

A focused GameMaker Windows VM fixture reproduced the original manhole Create
failure. The fix passed the normal floor layout, a missing center tile, and a
floor creation rejected because of overlap. Jock's rocket fixture exercised
range, line of sight, and nearby melee at 30 and 60 FPS. The room-clear fixture
compared both implementations and changed allegiance, van reservations, and
pending police spawns within the same frame. The usual check visited one of 360
candidates in the crowded fixture, down from 360.

Windows VM regression tests exercised YES at 30 FPS and NO at 60 FPS after loading a Robot checkpoint. The full Windows VM passed 10 selected regression cases. This round did not include physical Android or iOS device testing. See the [2.1.8 release notes](RELEASE-2.1.8.md).

## 2.1.7 / build 112

Seven selected Windows VM cases passed. See the [2.1.7 release notes](RELEASE-2.1.7.md).

## 2.1.6 / build 111

Seven selected Windows VM cases passed. See the [2.1.6 release notes](RELEASE-2.1.6.md).

## 2.1.5 build 110 — Custom characters and Skeleton revival

The current freshly compiled Windows VM passed ten explicitly selected native
cases, including 30/60 FPS logic coverage; five packaging-boundary checks also
passed. The two fixes are Custom-mode access to enabled additional characters
and Melting-to-Skeleton input/health/damage handoff. The additional-character
unlock report was not reproduced and remains unresolved; gold/crown/skin award,
startup file reload and actual loadout selection passed for all three roles.

See the [current 2.1.5 summary](validation/2.1.5-development-regression.json),
[source baseline](SOURCE_BASELINE.json) and [release notes](RELEASE-2.1.5.md).
Historical results below do not contribute to this release's test count.
Android versionCode 3000110 retains signing identity and verified 16KB layout.
iOS build 110 requires re-signing and retains the native runner with freshly
compiled game data. No phone, full random campaign or native Xcode test is claimed.
GAME_BUILD/save protocol remains 3004.

## 2.1.4 build109 — Melee, touch controls and compatibility maintenance

The newly compiled final Windows VM/input passed 37 explicitly selected native
cases. A hash-verified Python log records 190 passing checks. Earlier VM passes
are not inherited. See the [current validation summary](validation/2.1.4-development-regression.json)
for exact cases and evidence.

1. Reviewed Long Arms for the 17 tested NTTE/NTUF melee weapons (10 NTUF and 7 selected NTTE weapons), including front-melee fusion paths. The maintained source and final Windows VM did not reproduce the reported failure, so existing formulas are not presented as a new fix. After genuine mutation selection, a target grid spaced 4 pixels apart measured the distance to the original center of the farthest damaged target:40→60 pixels for light attacks at30Hz and44→60 at60Hz; heavy attacks measured56→80 at both rates. These values describe the sampled target centers. Form changes, weapon swaps and continuation also passed the current checks.

2. Corrected the mansion gold-station local index and transition-spiral warm-up. Existing guards for the seven screenshot paths involving stale walls, sparse settings reset, destroyed homing targets and instance creation from custom data scopes also ran again on the final current VM.

3. Measured Surgery text with the actual font and added line spacing, independently placing the title and description to prevent overlapping Chinese glyphs.

4. Drew Robot reboot YES/NO choices with an independent GUI camera and restored missing buttons after their authored appearance threshold, while preventing duplicate recreation or submission after a committed choice.

5. Optimized frequent projectile-family type, count and existence queries to avoid repeatedly assembling complete instance lists. Differential tests check legacy return values, types and invalid-input behavior; no phone frame-rate guarantee is made.

6. Removed the extra white arrow at the upper right of the Scythe form control, retaining its weapon icon, button and switching behavior.

7. Aligned the Parrot and Bubbles preference icon, label and switch columns, reserving space before each value and fitting long labels to the available width.

8. Refined continuous touch direction and fine movement, with checks for raw touch input, joystick deadzone and equal-time response at30/60Hz.

Android versionCode is 3000109, retaining application/signing identities and checked
16KB layout. iOS build 109 requires re-signing; new game data uses a retained native
Runner without a fresh Mac native build. GAME_BUILD/save protocol remains 3004.

The eight conclusions above cover the Long Arms review, seven screenshot crash paths,
Surgery text, Robot reboot choices, instance-query performance, the Scythe button,
preference columns and touch movement. Existing map, save, character and content cases
also run again on this final VM. Unknown random
maps and every weapon combination are not generally certified. Silent background desktop tests do not establish phone mixing or frame
rates. No physical Android/iOS, complete random campaign or universal FPS acceptance
is claimed.

## 2.1.3 build108 — Zone generation, Bubbles attacks and performance repairs

The newly compiled final Windows VM/input passed 32 explicitly selected native
cases. A hash-verified Python log records 160 passing checks. Earlier VM passes
are not inherited. See the [current validation summary](validation/2.1.3-development-regression.json)
for exact cases and evidence.

Guard native instance access in data callbacks, selected homing targets that disappear, orphaned impact-drone hitboxes and sparse settings-category resets. Open a shoreline entrance through only newly generated walls when a Coast area-orb component is sealed. Preserve final-puzzle tile coordinates, artwork and interaction after floor replacement, and rerun ordered key merges, enemy gates, delivery and reward checks.

Consume fired fly larvae once and prevent killed larvae from spawning again; exclude the quest bone from cursed weapon chests. Preserve Bubbles' last valid aim when a manual-aim gesture returns to the dead zone before release; verify both starting weapons with ability mode enabled and disabled while retaining deliberate outside cancellation.

Add the default-on Match Crosshair Color switch to the outline/health-color page. Disabling it returns desktop, gamepad and touch crosshairs to white. Stabilize the normal menu spiral's complementary-mask sampling at 60 Hz while preserving other portal animation.

Require sustained CPU-processing headroom before a 60 Hz recovery probe. If the probe fails, remain at 30 Hz for the scene; a new generation, menu or opt-out resets this protection, while pausing preserves it. Five continuously stable seconds accept a recovery. Compensate only real inherited native Alarm slots, and prune fused Quasar/melee laser candidates before the unchanged precise collision checks. These shared paths also serve added maps and the embedded hard mode. Physical Android/iOS frame rates and elimination of every unexplained crash are not claimed.

Android versionCode is 3000108, retaining application/signing identities and checked
16KB layout. iOS build 108 requires re-signing; new game data uses a retained native
Runner without a fresh Mac native build. GAME_BUILD/save protocol remains 3004.

This release validates the current selected cases for zone routes, object lifecycles,
Bubbles attacks, the final puzzle, crosshair colors, frame-rate control and fused lasers. Unknown random
maps and every weapon combination are not generally certified. Silent background desktop tests do not establish phone mixing or frame
rates. No physical Android/iOS, complete random campaign or universal FPS acceptance
is claimed.

## 2.1.2 build107 — Red Crystal paths, Robot reboot and augmentation UI repairs

The newly compiled final Windows VM/input passed 21 explicitly selected native
cases. A hash-verified Python log records 157 passing checks. Earlier VM passes
are not inherited. See the [current validation summary](validation/2.1.2-development-regression.json)
for exact cases and evidence.

Repair ordinary Red Crystal routes obstructed beside the hidden path; draw Robot reboot YES/NO in the final GUI layer with matching scaled hitboxes. Guard wall instances destroyed by melee collision callbacks and measure IDPD augmentation text layout. Add a default-on automatic frame-rate switch to Video settings while preserving motion and timer units across cap changes. Make the Bubbles ability preference fire weapon and skill bubbles together.

Android versionCode is 3000107, retaining application/signing identities and checked
16KB layout. iOS build 107 requires re-signing; new game data uses a retained native
Runner without a fresh Mac native build. GAME_BUILD/save protocol remains 3004.

This release validates Red Crystal paths, visible Robot reboot controls and touch input,
melee wall collisions, augmentation layout, automatic frame rate and combined Bubbles attacks. Unknown random
maps and every weapon combination are not generally certified. Silent background desktop tests do not establish phone mixing or frame
rates. No physical Android/iOS, complete random campaign or universal FPS acceptance
is claimed.

## 2.1.1 build106 — Disabled-content compatibility, water and Robot UI repairs

The newly compiled final Windows VM/input passed 34 explicitly selected native
cases. A hash-verified Python log records 403 passing checks. Earlier VM passes
are not inherited. See the [current validation summary](validation/2.1.1-development-regression.json)
for exact cases and evidence.

Repair disabled NTUF scalar/fusion presets with per-character default starters and disk migration; hide disabled Bubbles selection/statistics and gate Undergrowth factories. Preserve native actor pixels in all water intermediates; optimize content queries/menu synchronization. Suppress authored unlock notices in console runs, normalize notification text color and anchor Robot YES/NO to the live viewport. Correct Custom starting-mutation overflow, reuse the settings scrollbar and preserve scrolled icon hitboxes.

Android versionCode is 3000106, retaining application/signing identities and checked
16KB layout. iOS build 106 requires re-signing; new game data uses a retained native
Runner without a fresh Mac native build. GAME_BUILD/save protocol remains 3004.

This release validates disabled-content preset migration, selection/statistics filtering,
water pixels, notification rendering, the Robot blue-screen lifecycle, and custom mutation
scrollbar dragging and final-row selection. Unknown random
maps and every weapon combination are not generally certified. Silent background desktop tests do not establish phone mixing or frame
rates. No physical Android/iOS, complete random campaign or universal FPS acceptance
is claimed.

## 2.1.0 build105 — Content controls, walls and drone fixes

The newly compiled final Windows VM/input passed 28 explicitly selected native
cases. A hash-verified Python log records 403 passing checks. Earlier VM passes
are not inherited. See the [current validation summary](validation/2.1.0-development-regression.json)
for exact cases and evidence.

Fix reciprocal allied-fire collisions for Hyperion drones and batch dense interception effects; repair duplicate Red Caves walls, isolated caps and road boundaries; match the Storms locked silhouette and translate the Beetle unlock hint. Add default-on independent NTUF and Undergrowth switches: disabling NTUF greys out its other settings, both switches are locked during live runs, and Continue retains the saved packs. Add NTTE-style NTUF charge bars, persistent achievement exclusion for console/practice/custom runs, and weather music in the triggering room. Fix native content-switch input, allied Powder Hammer provenance, and the complete Cyberspace return including old saves. Block console-run gold/content persistence and isolate NTTE/NTUF custom progress per preset slot.

Android versionCode is 3000105, retaining application/signing identities and checked
16KB layout. iOS build 105 requires re-signing; new game data uses a retained native
Runner without a fresh Mac native build. GAME_BUILD/save protocol remains 3004.

This release validates the selected content switches, charge HUD, achievement exclusion,
same-room weather music, drone collisions and red terrain scenarios. Unknown random
maps and every weapon combination are not generally certified. Silent background desktop tests do not establish phone mixing or frame
rates. No physical Android/iOS, complete random campaign or universal FPS acceptance
is claimed.

## 2.0.5 build103 — Resume audio, outline settings, walls and level exits

The newly compiled final Windows VM/input passed 82 explicitly selected native
cases. A hash-verified Python log records 398 passing checks. Earlier VM passes
are not inherited. See the [current validation summary](validation/2.0.5-development-regression.json)
for exact cases and evidence.

- Address resume laser loops, Bubbles' B-skin tooltip and the locked Storms silhouette.
- Add player/Pet outline and color controls to Video settings, sharing the local healthbar color.
- Route Bubbles' preferred ability through attack controls.
- Address wall tops/gaps, Crown Vault exits, Lair return entrapment and invisible invulnerable Pirate entities.
- Count actual combat deaths for Carnivorous Enzymes, retaining its original thirteen-kill one-health heal and preventing duplicate counting.
- All 82 selected native cases on one VM and 398 Python checks passed. Claims remain limited to the selected evidence; Hardmode is unchanged.

Android versionCode is 3000103, retaining application/signing identities and checked
16KB layout. iOS build 103 requires re-signing; new game data uses a retained native
Runner without a fresh Mac native build. GAME_BUILD/save protocol remains 3004.

This release accepts only the selected resume-laser and Pirate lifecycle scenarios.
Other menu mixing and unknown invisible-enemy scenarios are not generally certified. Silent background desktop tests do not establish phone mixing or frame
rates. No physical Android/iOS, complete random campaign or universal FPS acceptance
is claimed.

## 2.0.4 build102 — NTTE + NTUF 2.0.4: mutation pool, passages, artwork and Ultimate Quest revision

The newly compiled final Windows VM/input passed 72 explicitly selected native
cases. A hash-verified Python log records 362 passing checks. Earlier VM passes
are not inherited. See the [current validation summary](validation/2.0.4-build102-development-regression.json)
for exact cases and evidence.

Fix HQ augments and mini mutations leaking into ordinary level-ups while preserving dedicated acquisition and the explicit main-pool augment option. Repair hidden-path/solid-wall collision boundaries in the red crystal cave. Restore authored loadout portraits for Bubbles starter weapons while preserving ordinary weapon drawing fallback. Package missing boss introduction artwork and path aliases to prevent missing-artwork introduction errors. Preserve boss artwork through native pauses and restore it after interrupted introductions. Prevent ordinary level-clear exits during unfinished Ultimate Quest encounters while preserving sequential merges, reward unlocking and native Crown exits.

Android versionCode is 3000102, retaining application/signing identities and checked
16KB layout. iOS build 102 requires re-signing; new game data uses a retained native
Runner without a fresh Mac native build. GAME_BUILD/save protocol remains 3004.

Persistent menu audio noise remains unresolved. Specific charmed-host possession
and wall-top Jungle awakening blockers have verified repairs; unknown invisible
enemy scenarios are not generally certified. Silent background desktop tests do not establish phone mixing or frame
rates. No physical Android/iOS, complete random campaign or universal FPS acceptance
is claimed.

## 2.0.4 — NTTE + NTUF 2.0.4: weather, walls and input repairs

The newly compiled final Windows VM/input passed 67 explicitly selected native
cases. A hash-verified Python log records 256 passing checks. Earlier VM passes
are not inherited. See the [current validation summary](validation/2.0.4-development-regression.json)
for exact cases and evidence.

Fix the blizzard right-edge seam, the Chinese Lightring label, area callback errors, and laboratory/HQ secret-room wall sides. Repair the reproduced City 17 hostile ghost possession of an allied host and Jungle wall-ambush landing handoff. Pocket Teleporter retains continuous stick angles and short taps; improve controller routing, Android device assignment and disconnect recovery. Reduce repeated module lookups and dense drone-interception work, coalescing overlapping flashes and sound requests while preserving individual hostile projectile destruction, native callbacks and random sequences. Fix premature native GameOver during Robot blue-screen revival and short 60 Hz menu taps being lost to repeated sampling; retain genuine YES Cyberspace travel and the original NO death flow. Check current local input ownership in character selection and settings so stale direction presses left by a removed touch joystick cannot keep changing menu choices.

Android versionCode is 3000100, retaining application/signing identities and checked
16KB layout. iOS build 100 requires re-signing; new game data uses a retained native
Runner without a fresh Mac native build. GAME_BUILD/save protocol remains 3004.

Persistent menu audio noise remains unresolved. Specific charmed-host possession
and wall-top Jungle awakening blockers have verified repairs; unknown invisible
enemy scenarios are not generally certified. Silent background desktop tests do not establish phone mixing or frame
rates. No physical Android/iOS, complete random campaign or universal FPS acceptance
is claimed.

## 2.0.3 — Weapon, area and native interaction repairs

The newly compiled final Windows VM/input passed 43 explicitly selected native
cases. A hash-verified Python log records 153 passing checks. Earlier VM passes
are not inherited. See the [current validation summary](validation/2.0.3-development-regression.json)
for exact cases and evidence.

Repair background initialization during area-orb generation, conflicts between wall-top decoration and solid-wall transitions, and swing ownership and offhand reloads for added melee weapons. Restore NTUF metadata after weapon-table reconstruction; correct Bubbles' starting weapon and skill HUD during ordinary play and pause; add a separate skill-toggle preference; and guard statistics display against legacy/default save fields. Aurora processing now uses native instance traversal to avoid repeated allocation and whole-map filtering. This desktop optimization does not establish that overall phone slowdown is resolved.

Correct NTUF ammo augments for ordinary, cursed and NTTE-configured bags while preserving authored multipliers and per-player ammo bonuses. HYPERION drone and shock interception now follows a projectile's current team, preserving allied shots, including reflected shots that have become friendly. Palace moving-block contact uses the authored player-push behavior while retaining the moving-wall proxy. Outline tinting no longer depends on desktop fog and preserves alpha and caller drawing state. Reduce only Heavy Seal's spin transient gain, retaining its source pitch and emphasis ratio.

Repair Crystal copies of sources suspended by wall-top or native PalankingToss controllers. Each copy owns an independent Top or Toss controller and restoration state, preserving its current motion and vertical phase. Native landing/Cleanup restores each body separately, retaining Top alarm restoration and authored Toss landing damage. This is a specific clone repair: the exact target in the original invisibility recording remains unidentified, so it does not establish a fix for all invisible enemies. Persistent low-frequency menu noise or clipping remains unlocated; the separate Heavy Seal gain change does not resolve that report.

All 153 final Python checks and all 43 selected native cases passed on the same final VM; the native run wrapper exited with code 0. Coverage includes 24 natural City maps and focused 30/60 Hz Top and Toss checks. No physical Android/iOS, complete random campaign or universal FPS acceptance is claimed.

Android versionCode is 3000099, retaining application/signing identities and checked
16KB layout. iOS build 99 requires re-signing; new game data uses a retained native
Runner without a fresh Mac native build. GAME_BUILD/save protocol remains 3004.

Persistent menu audio noise remains unresolved. Invisible enemies have no verified
repair. Silent background desktop tests do not establish phone mixing or frame
rates. No physical Android/iOS, complete random campaign or universal FPS acceptance
is claimed.

## 2.0.2 — Weather, moving traps and NTUF interface repairs

The newly compiled final Windows VM/input passed 32 explicitly selected native
cases. A hash-verified Python log records 118 passing checks. Earlier VM passes
are not inherited. See the [current validation summary](validation/2.0.2-development-regression.json)
for exact cases and evidence.

This round repairs Aurora background-colour access, weather compatibility cost,
the locked Storm Crown icon, Palace moving traps, invalid saved Bubbles starters, wall-spawned JungleFly landing,
statistics/credits layout, a separate NTUF custom-weapon section and goto area labels.

Android versionCode is 3000098, retaining application/signing identities and checked
16KB layout. iOS build 98 requires re-signing; new game data uses a retained native
Runner without a fresh Mac native build. GAME_BUILD/save protocol remains 3004.

Persistent audio noise remains unresolved. Silent background desktop tests do not
establish phone mixing or frame rates. No physical Android/iOS, complete random
campaign or universal FPS acceptance is claimed.

## 2.0.1 — Lifecycle, Bubbles and saved weapon repairs

The newly compiled final 2.0.1 VM/input passed 14 explicitly selected native
cases. A hash-verified Python log records 112 passing checks. The earlier 20
native cases remain evidence for their earlier VM, not this final VM. The Python
receipt binds its log/count, without a historical source-snapshot binding.

Bubbles A/B each completed real new games and actual death-to-Retry at 30/60 FPS:
8 trials and 24 real Slash hits through desktop attack, touch tap and hold-release.
The 60 FPS trials cover both logic-tick phases. Retry creates a new player while
preserving the content registry. Other cases cover real proto-chest save/retrieve/
fire, corrupt references, console, retry/menu lifecycle, weather, Captain's chair,
friendly projectiles, continue and Scary Face. Earlier complete Event-weather
evidence belongs to the historical VM.

APK/IPA version, identifier, source binding and structure were checked. Android
versionCode is 3000097, retaining the signing identity and checked 16KB alignment.
iOS build is 97 and requires re-signing; freshly compiled game data uses a retained
native Runner, without a fresh Mac native build. GAME_BUILD remains 3004.

Persistent low-frequency/popping audio is unresolved. Silent desktop ownership
checks do not establish correct phone mixing. No physical Android/iOS, complete
random campaign or universal FPS acceptance was performed; desktop timing does
not establish phone frame rates. See the [validation summary](validation/2.0.1-development-regression.json)
and [source baseline](SOURCE_BASELINE.json).

## 2.0.0 — NTTE + Uncharted Frontier

88 cases passed on the same final Windows VM/input, with 94 Python checks,
covering 30/60 FPS modes, four genuine Bubbles starts, 12 actual manual weapon
exchanges/recoveries, weather/interactions, walls/hidden rooms, Wormhole NTTE
damage attribution, save/continue and rendering. See the
[validation summary](validation/2.0.0-development-regression.json) and
[source baseline](SOURCE_BASELINE.json) for source/VM/input/package hashes.

2.0.0 normalizes platform-version metadata; the game corner retains shorthand
2.0. The 88 selected cases and 94 Python checks belong to the identical verified
VM. Separate member-by-member provenance verifies unchanged assets, VM and
native libraries. No new VM run or complete retained historical test suite is
claimed.

The confirmed packed-wall weapon ejection path was fixed; generic weapon
deletion was not reproduced. Bubbles screenshots contain the world only;
GUI evidence comes from actual draw callbacks. No physical Android/iOS,
complete random-campaign, or universal 60 FPS acceptance was performed.
Desktop performance diagnostics do not establish phone frame rates.

APK/IPA identity, structure, versions and compilation inputs were verified.
Android retains signing identity and 16KB alignment, versionCode 3000096.
iOS build 96 requires re-signing and combines new game data with a retained
native Runner; it is not a fresh native Mac build. GAME_BUILD remains 3004.

## 1.2.7

62 final Windows VM regressions passed in 30/60 FPS modes, with 156 actual Draw image comparisons and 31 Android updater Java host checks. Coverage includes Lab/HQ delayed chambers, doors and native clear lifecycle, packed-wall interactions, static object updates, regional Coast swimming composition and fallbacks, plus prior fusion, Red corridor and vine regressions. A single-swimmer diagnostic reduced copied pixels by about 92%; this is not a total-cost or phone-FPS improvement figure.

Tests use isolated saves, a private desktop that is never activated and process muting. Package version, identity, structure, updater and compiled-fix preservation are verified; Android retains its certificate and 16KB alignment. Android versionCode 3000095, iOS build 95; GAME_BUILD 3004 retained. No physical-phone or full random-campaign acceptance, so no particular mobile FPS is promised. iOS uses freshly compiled VM data and a retained runner, requires re-signing and is not a fresh native Mac build.

## 1.2.6

45 selected final Windows VM regressions passed at30/60FPS, plus31 Android updater Java host checks. Coverage includes actual PlayerFiring across18 inherited effect families, native piercing/reflection, sticky follow/release, both Gun Gun merge positions, copies and delayed shots, Red corridor masks,22 terrain checks, precise blast/script carving, sparse distant-room fill and vine interaction. All77 original specialized fusion callbacks and44 lifecycle routes are inventoried; all weapon-pair combinations were not exhaustively played.

Tests use isolated saves, a private desktop that is never activated and process muting. Package version/identity/structure and compiled-fix preservation are verified; Android retains its certificate and16KB alignment. Android versionCode3000094, iOS build94; GAME_BUILD3004 retained. No physical-phone or full-campaign acceptance. iOS uses freshly compiled VM data and a retained runner, requires re-signing and is not a fresh native Mac build.

## 1.2.5

19 selected Windows VM cases passed at 30/60 FPS on the final frozen 1.2.5 / internal93 build, plus 31 Android updater Java host checks. Coverage includes dormant/armed van reservations, the exact sole-enemy timeout and Boss protection, native corpse portals, Big Bat morph effects, original/new Player and enemy rendering in six sink states, full sea compositing and the original wading motion/RNG oracle. The maximum pixel channel difference was 1. Timings for 24 swimmers describe the desktop backend, not Android device FPS.

Audio dispatch, RNG and invalid-handle protection were checked silently; phone-speaker listening was not performed. Package version, identity, structure and compiled-fix preservation checks passed; Android retains its certificate and 16 KB alignment. Android versionCode3000093, iOS build93; GAME_BUILD3004 remains unchanged. No physical-phone, full-campaign or fresh native Mac-build acceptance was performed. iOS uses new VM data and the retained runner and requires re-signing.

## 1.2.4

24 selected Windows VM regression cases passed at 30/60 FPS on the final frozen 1.2.4 / internal 92 build. Coverage includes native HUD/touch-label pixel comparison, consecutive blasts and interrupted cap reordering, entrance HP and old-continuation migration, real Caves nest release and adoption, native portal transitions into Cursed Caves with automatic conversion, JSON continuation and another transition preserving the cursed form, hidden-area terrain, wall props, pet transitions, last-enemy portals, language persistence and update settings.

31 Android updater Java host checks passed. Package version, identity, structure and compiled-fix preservation checks passed for both platforms; Android retains its signing certificate and passes 16 KB alignment checks. Android versionCode 3000092, iOS build92; GAME_BUILD 3004 is unchanged. No physical-phone, full-campaign or fresh native Mac-build acceptance was performed. iOS uses newly compiled VM data with the retained runner and requires re-signing.

## 1.2.3

21 selected Windows VM regression cases passed at 30/60 FPS on the final frozen 1.2.3 / internal 91 build. Coverage includes natural Undergrowth generation, Fossil Cannon and pet combat, three map seeds before and after looping, portals at the last hostile death point, Crystal Spider wall-break release and two real level transitions, Lair Cat movement and shadow pixels, Jungle behavior, the existing timeout, portal UI guards, language persistence and updates.

The Android updater passed 31 Java host checks. Both packages passed version, identity, structure and retained compiled-repair checks; Android preserves its signing identity and passes 16 KB alignment checks. Android versionCode3000091, iOS build91 and save-format GAME_BUILD3004 are retained. No physical-phone, full-campaign or fresh native Mac acceptance was performed. iOS uses new VM data with the retained runner and requires re-signing.

## 1.2.2

32 selected Windows VM cases passed at 30/60 FPS on the final frozen 1.2.2 / internal 90 build. Coverage includes Vine chest metadata, the cleared Scrap3-3 entrance, Millipede departure, Jungle Assassins, corpse countdown ownership, a real Undergrowth route, and Crystal Spider wall generation, native wall blast release, pickup, JSON continuation and two real portal room transitions. Additional checks cover updates, language persistence, Details+, golden loadout saves, healing/explosions and Pizza spawning.

The Android updater passed 31 Java checks. APK/IPA audits verify versions, app identities, retained compiled functions and structure; Android retains its signing identity and passes 16 KB alignment checks. GAME_BUILD 3004 is unchanged. No physical-phone, full-campaign or fresh native Mac acceptance was performed. iOS uses new VM data with the retained runner and requires re-signing.

## 1.2.1

15 selected Windows VM cases passed at actual30/60 FPS. Checks cover real Pitcher Plant healing/explosions and effect lifecycles, real disk reload of three NTTE golden weapons, exact Details+ batch/fallback pixel equivalence to native sprite drawing, and native Nuke/blast geometry and RNG comparisons against the independent original constructor. Pizza coverage includes late/invisible walls, neutral Rat conversion and16 real generations. CatHole checks cover outside/late-wall covers and the real Pizza-to-Lair drain expansion, with19 covers observed at each rate.

The final build also covers fixed MEGA page parsing, prompts, and confirmation/cancellation. Earlier internal build87 has a separate37-case30/60 record; it is not counted as final-build results.

The Android updater passed 31 Java checks. Package audits cover versions, signing, structure and retained compiled functions; internal build89. Desktop timings show reduced CPU work, not measured mobile FPS. No physical-phone, full-campaign or fresh native Mac acceptance was performed. iOS combines newVM data with the retained runner and requires re-signing.

## 1.2.0

26 selected Windows VM cases passed at 30/60 FPS. Details+ checks cover the native video toggle, normal/debug-mode disk-save and reload, restoration on disable, bounded/idempotent decoration, floor/scorch pairing, six statue/death/corpse lifecycles, geometry counts, gameplay RNG preservation and on/off offscreen rendering captures. All 76 frames of the 40 sprites were checked against source pixels, frame dimensions and origins.

Regressions also cover actual area terrain, natural crown-statue entry, Undergrowth content and routing, Pizza shadow pixels, menus, fusion weapons, updates and the last-enemy rule. The Android updater passed 31 Java checks. Both packages passed frozen-source binding, version/signature/structure and Details+/Undergrowth compiled-code retention audits. Android versionCode is 3000085; iOS CFBundleVersion is 85.

No physical-phone acceptance, fresh native Mac build or full-campaign acceptance was performed. iOS uses new VM data with the retained runner and requires re-signing. [Downloads](https://github.com/ArkinTide/NTTE-Mobile-Port/releases/tag/1.2.0).


## 1.1.0

21 selected Windows VM cases passed at 30/60 FPS. Coverage includes new entities/weapons/terrain, bidirectional fusion, native collision and terminal callbacks, 1.0.x continuation-handle migration, a scheduled Scrap3-3 entrance→Undergrowth→Jungle route, a 10-second combat soak, chest-first entrance closure and Last Wish refund. Retained regressions cover Pizza shadow pixels, localized menus, drop pools, updates and related continuation paths.

The Android downloader passed 31 Java checks. Both installers passed frozen-source binding, version/signature/structure and compiled-function preservation audits. Android versionCode is 3000083; iOS CFBundleVersion is 83.

No physical-phone acceptance or fresh native Mac build was performed; these tests are not full-campaign acceptance. iOS uses newly compiled VM data with the retained native runner and requires re-signing. [Downloads](https://github.com/ArkinTide/NTTE-Mobile-Port/releases/tag/1.1.0).


## 1.0.4

9 selected Windows VM cases passed at 30/60 FPS: `PizzaShadow104Tests`, `PizzaShadow104NaturalTests`, `PizzaShadow78Tests`, `OptionalShadowNativeTests`, `IOSShadowPresentTests`, `TopShadowNativeDrawTests`, `SewerPizzaNaturalEntryTests`, `UpdateCheckTests`, `UpdateStartupMenuTests`.

New pixel regressions cover six intact/broken-floor, corner and empty-floor configurations. Unclipped original shadows provide a negative control; every pixel preserves valid interior coverage while excluding exterior wall-shadow pixels. Actor shadows are compared exactly. Three naturally generated Pizza seeds cover complete shadow surfaces at both rates and exercise native wall-side/top draw calls for exception safety. Existing iOS-compatible shadow presentation, optional/top shadows, actual Sewer-to-Pizza entry and updater prompts also pass.

The shared repair is synchronized to Android. The native downloader passed 31 Java checks; both installers passed compiled-function preservation, version, structure and signing audits. Android versionCode is 3000081 and iOS CFBundleVersion is 81, with game version 1.0.4.

No physical-phone acceptance or fresh native Mac compilation was performed. iOS uses freshly compiled VM data with the retained runner and requires re-signing. [Downloads](https://github.com/ArkinTide/NTTE-Mobile-Port/releases/tag/1.0.4).


## 1.0.3

19 selected Windows VM cases passed at 30/60 FPS: `CatWarning78Tests`, `GatorStatueNativeTests`, `SecretWeapon78Tests`, `PizzaSpawn78Tests`, `PizzaShadow78Tests`, `MergedChinese78Tests`, `PizzaPropHurt78Tests`, `QuestDrop78Tests`, `RoadmapLoop78Tests`, `RoadmapNativeTests`, `RoadmapPlayerIconsTests`, `ChestDropNativeTests`, `InitialChestsNativeTests`, `BeetleMenuTests`, `Followup69PresentationNativeTests`, `OptionalShadowNativeTests`, `UpdateCheckTests`, `UpdateStartupMenuTests`, `SewerPizzaNaturalEntryTests`.

Coverage includes actual telegraph/shadow/fusion-name pixels and glyph ranges, blessing callbacks, native chest and pickup collision ordering, preview rollback, 16 actual Pizza generations, furniture hurt animations, secret-component exclusion, and loop 1/2 roadmap rendering. The real Sewer→Pizza route uses native firing, explosion, Portal collision, room restart and destination Draw events. Its former straight-line launch planner rejected the same seed at 60 FPS with both old and repaired sources. Only the test's natural launch-angle search was expanded; terrain and transition assertions were preserved, as were the original failure records.

Official semantic versions and title-screen prompts were checked in the VM. The changed native Android downloader policy passed 31 fresh Java host checks for version/URL rules, streaming hash, truncation, corruption and cancellation. Shared Android source is synchronized. Final installers passed compiled-function preservation, metadata, signing and structure audits. Android retains its signer and 16 KB ZIP alignment. iOS uses a freshly compiled VM export and verified retained runner; re-signing is required.

Installers: [1.0.3 release](https://github.com/ArkinTide/NTTE-Mobile-Port/releases/tag/1.0.3). No physical Android/iPhone acceptance, fresh native Mac compilation or full-MOD end-to-end acceptance was performed.


## 1.0.2 (candidate77)

Fourteen selected Windows VM tests passed at both 30 and 60 FPS: `UpdateStartupMenuTests`, `UpdateCheckTests`, `SealKingMusicTests`, `PitSquidMusicPhaseTests`, `MusicBossRoutingTests`, `GoldenLoadoutDisplayTests`, `WeaponLoadoutNativeTests`, `LanguagePreferencePersistenceTests`, `PortalSelectionTransitionTests`, `RoadmapPlayerIconsTests`, `ParrotPerchShadowTests`, `DummyAmbushMusicTests`, `WorldEventsDummyWorldTests`, `BossClassificationNativeTests`.

The update prompt, both boss music issues and golden loadout preview reproduced failures before repair. Music tests enable real audio and execute Palanking phase5, PitSquid clear-room Step, first-rise decision and emergence Step, and native MusCont.Alarm2. They assert playing voice handles and stable repeated requests. Golden loadout tests compare the real collapsed menu pixels against the correctly supplied native renderer for three NTTE golden modules and a golden fusion. Existing language persistence, mutation selection and stored-weapon regressions were also checked. Added native roadmap/default-icon pixel comparisons, both Parrot skins perched on a real shell, displaced-Dummy/missing-spawn-wall music tests, a naturally generated complete ambush/death sequence, and Boss classification checks. The user clarified that no Boss actually died; only victory music played. An early observer detected normal pet damage and was corrected to isolate it, not counted as a bug reproduction.

Final compiled functions, metadata and installer checks passed on both platforms. Android retains its signing identity and passes 16 KB ZIP alignment. The unchanged native updater policy retains its 20-check passing record with the same source hash. iOS packages a new VM export with the verified retained runner and requires re-signing.

Installers are on the [1.0.2 release page](https://github.com/ArkinTide/NTTE-Mobile-Port/releases/tag/candidate77). Physical Android/iPhone acceptance, a fresh native Mac compilation and full-MOD end-to-end acceptance were not performed.

## 1.0.1 (candidate76)

Eight selected Windows VM tests passed at both 30 and 60 FPS: `PortalSelectionTransitionTests`, `LanguagePreferencePersistenceTests`, `LastEnemyHiddenTimeoutTests`, `LastEnemyTimeoutNativeTests`, `WorldCompletionNativeTests`, `UpdateCheckTests`, `MenuReminderPersistenceNativeTests`, `MenuNativeTests`.

Both new regressions reproduced failures before the fixes. Portal tests exercise the real mutation controller, two native selections and generation, queued corpse callbacks, paused/ended/generation phases, and legitimate empty-combat portals. Language tests click the actual menu row and check immediate disk writes, independent save reloads and locale reinitialization in normal and practice save branches; unrelated progress remains intact.

The full menu image regression first exceeded a 120-second deadline. The identical build passed both rates when run alone with a 360-second deadline; the initial timeout evidence is retained.

Changed compiled functions were checked in both final installers. Android signing, 16 KB ZIP alignment, version and updater entry checks passed. The Java updater policy source is unchanged; its 20-check passing record is reused with the same source hash. iOS VM export, retained-runner compatibility, Payload and version checks passed.

Installers are on the [1.0.1 release page](https://github.com/ArkinTide/NTTE-Mobile-Port/releases/tag/candidate76). Physical Android/iPhone acceptance, a fresh native Mac compilation and full-MOD end-to-end acceptance were not performed this round.

## 1.0.0 (candidate75)

Nine selected Windows VM tests passed at both 30 and 60 FPS: `CrystalWaterLightningTests`, `RavenLiftTargetTests`, `BubbleMergeColdStartTests`, `LastEnemyHiddenTimeoutTests`, `LastEnemyTimeoutNativeTests`, `UpdateCheckTests`, `MergedLightningUnitTests`, `BubbleWeaponTests`, and `MenuNativeTests`.

Desert/Jungle tests cover real flying Ravens, dormant assassins, zero-HP remnants, the full one-minute threshold, pauses, native death/drop/corpse callbacks, and native empty-room portal retries with no allies or corpse. Bosses and generic spawn transitions are protected. No wall-position removal rule is used. Crystal tests exercise actual ambient/attack events and child arcs in Oasis/Trench while retaining ordinary weapon conduction.

All 20 Android native updater policy checks passed. Final APK signing, 16 KB ZIP alignment, updater entry points, version, and package identity were verified. The iOS VM export, retained-runner registrations, Payload, and version checks passed. Changed compiled functions were compared with the final game data in both installers.

Installers are on the [1.0.0 release page](https://github.com/ArkinTide/NTTE-Mobile-Port/releases/tag/candidate75). These are targeted automated regressions. Physical Android/iPhone acceptance, a fresh native Mac compilation, and full-MOD end-to-end acceptance have not been performed this round.

## candidate74: updater

- `UpdateCheckTests`, `MenuNativeTests`, and `MenuReminderPersistenceNativeTests` passed in Windows VM at 30 and 60 FPS.
- The native Android updater compiled successfully. Twenty Java policy checks cover streaming, length/SHA-256 verification, corruption, cancellation, and URL/redirect rules.
- All 84 Chinese characters used by the updater exist in the current body font. The iOS VM export and retained-runner function-registration compatibility audit passed.
- This round did not include physical Android/iPhone downloads or in-place installation, or a fresh native Mac build. Installation permission and sideload signing still require device-side action.

The candidate74 APK, IPA, and SHA-256 checksums are on the [release page](https://github.com/ArkinTide/NTTE-Mobile-Port/releases/tag/candidate74). Final package updater code was compared function-by-function with the compiled exports. Android installation permission, scoped FileProvider paths, signing, and 16 KB ZIP alignment checks passed.

## candidate73: preceding repair baseline

The following 10 candidate73 Windows VM regression cases passed at both 30 and 60 FPS:

- `CrystalWaveAccuracyNativeTests`
- `LastEnemyTimeoutNativeTests`
- `ActorFireTests`
- `ActorMountTests`
- `CrystalCloneNativeTests`
- `ActorBirthCaptureNativeTests`
- `BossClassificationNativeTests`
- `GroundEnemyNoKillNativeTests`
- `WorldKillEnemiesTests`
- `TrenchCompletionPreventNativeTests`

This candidate repairs a missing `accuracy` property in delayed Crystal Ally projectile bursts.
It also sets the same remaining non-Boss enemy's health to zero after it has continuously been the sole enemy for more than 60 gameplay seconds, allowing the normal death flow to run.
Paused time does not count. Additional enemies, a changed target, conversion to an ally, or a room change reset the timer.

Shared Android source and the iOS VM export were checked.
Both installers passed resource/structure and relevant signing-compatibility checks.
This round did not include physical-phone testing, a fresh native Mac build, or complete end-to-end acceptance of every MOD feature.

The historical candidate73 APK, IPA, and SHA-256 checksums remain available through [GitHub Releases](https://github.com/ArkinTide/NTTE-Mobile-Port/releases/tag/candidate73).
Before upload, both installer hashes were checked against the candidate73 delivery record.
Personal logs and build artifacts are excluded from the Git source tree.
