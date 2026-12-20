# NTTE + NTUF 2.1.11 / build 116

## Changes

- Bubble's character preference now maps the ability button to the Bubble ability and suppresses weapon firing for the duration of that ability mode.
- The preference text is USE ABILITY WITHOUT WEAPON ATTACKS in English and 使用技能时不同时进行武器攻击 in Simplified Chinese.
- Bubble recoil keeps the desktop NTUF impulse and survives the two host physics steps needed by the 30 Hz race logic and 60 Hz Player Step.
- Android packaging retains the existing package name and signing identity. The Android version is 2.1.11 with versionCode 3000116.

## PC behaviour

The Windows NTUF behavior keeps the desktop recoil impulse. The Bubble ability preference controls the ability input and weapon suppression described above.

## Mobile differences

Touch and controller inputs use the same preference gate. Turning the preference off restores the independent weapon and ability controls.

## Files

- project/scripts/scrFrontier_bubbles_attack205/scrFrontier_bubbles_attack205.gml
- project/scripts/scrFrontier_bubbles_preferences/scrFrontier_bubbles_preferences.gml
- project/scripts/frCode_bubbles_race_281957844c/frCode_bubbles_race_281957844c.gml
- project/objects/Player/Step_0.gml

## Checks

Fourteen selected Windows VM regression cases passed, including Bubble ability, preference, recoil, touch, and controller input paths at 30 Hz and 60 Hz. Physical Android device testing remains pending.
