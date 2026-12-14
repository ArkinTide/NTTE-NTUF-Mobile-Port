# NTTE + NTUF 2.1.10 · build 115

## 简体中文

- 修复泡泡角色发射泡泡时后坐力弱于电脑版 NTUF 的问题。手机端现在保留电脑版技能中的 `motion_add(gunangle, -3)` 冲量，不再受移动时间缩放影响。
- Android versionCode 为 3000115，应用包名及签名身份保持不变，可覆盖安装 2.1.9。
- iOS build 为 115。IPA 需要重新签名。存档协议保持 3004。

本轮 13 项 Windows VM 回归通过。未进行 Android／iOS 真机测试，也未进行新的 Xcode 原生编译。

## English

- Fixed Bubbles’ weaker mobile recoil when firing bubbles. The mobile build now preserves the desktop NTUF `motion_add(gunangle, -3)` impulse without applying mobile motion time scaling to this skill call. Other scaled movement calls are unchanged.
- Android versionCode is 3000115. The package name and retained signing identity are unchanged, so the APK can update 2.1.9.
- iOS build is 115. The IPA requires re-signing. The save protocol remains 3004.

All 13 selected Windows VM regression cases passed. No physical Android/iOS device test or new native Xcode compilation was performed.

## Packages

- Android APK — `NuclearThrone.NTTE-NTUF-Android-2.1.10.apk`, 305987270 bytes, SHA-256 `4830df987f54140b64615358281265e847f9b0f4f9d0ac3a5500bb26806387db`.
- iOS IPA — `NuclearThrone.NTTE-NTUF-iOS-2.1.10.ipa`, 213200694 bytes, SHA-256 `b7ddedfc06761adaf013984c9873bba4151b7d8c4b17885e76863f10a9169d21`.
- Verify both files with `SHA256SUMS-NTTE-NTUF-2.1.10.txt`.
