# NTTE + NTUF 2.1.11 / build 116

## Changes

- Bubble's character preference now maps the ability button to the Bubble ability and suppresses weapon firing for the duration of that ability mode.
- The preference text is USE ABILITY WITHOUT WEAPON ATTACKS in English and 使用技能时不同时进行武器攻击 in Simplified Chinese.
- Bubble recoil keeps the desktop NTUF impulse and survives the two host physics steps needed by the 30 Hz race logic and 60 Hz Player Step.
- Android packaging retains the existing package name and signing identity. The Android version is 2.1.11 with versionCode 3000116.
- The iOS package keeps gameplay in landscape while the app-level orientation callback lets system alerts choose a compatible orientation. The iOS viewport normalizes portrait-ordered display dimensions to prevent a stretched landscape frame.
- The final Android APK is aligned after packaging and signed with the retained NTTE identity. A release validator checks the complete APK, not only the native libraries.

## PC behaviour

The Windows NTUF behavior keeps the desktop recoil impulse. The Bubble ability preference controls the ability input and weapon suppression described above.

## Mobile differences

Touch and controller inputs use the same preference gate. Turning the preference off restores the independent weapon and ability controls.

## Files

- project/scripts/scrFrontier_bubbles_attack205/scrFrontier_bubbles_attack205.gml
- project/scripts/scrFrontier_bubbles_preferences/scrFrontier_bubbles_preferences.gml
- project/scripts/frCode_bubbles_race_281957844c/frCode_bubbles_race_281957844c.gml
- project/objects/Player/Step_0.gml
- project/scripts/scr_window_set_fullscreen/scr_window_set_fullscreen.gml
- tools/fix_ios_alert_orientation.py
- tools/verify_android_installability.py

## Checks

Fourteen selected Windows VM regression cases passed, including Bubble ability, preference, recoil, touch, and controller input paths at 30 Hz and 60 Hz. Physical Android device testing remains pending.

Both packages passed ZIP, version and orientation checks. The APK also passed alignment and signature verification. The IPA requires re-signing before installation. Physical iOS and Android installation checks remain pending. See the [phone checklist](changes/2.1.11-mobile-package-alignment.md).

## SHA-256 for the corrected 2.1.11 packages

Check the IPA before re-signing it. Re-signing changes its hash.

```text
61a8bb5c2d4aad0a2e2a8a67474e509ee1b97b9398ae16a5648c0bb54a1fc549  NuclearThrone.NTTE-NTUF-Android-2.1.11.apk
926da4d0481585f5f5e1b6a894db505cb8269e7c488674490710e88449d40958  NuclearThrone.NTTE-NTUF-iOS-2.1.11.ipa
```
