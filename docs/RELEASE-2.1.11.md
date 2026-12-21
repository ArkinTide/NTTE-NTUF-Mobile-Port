# NTTE + NTUF 2.1.11 · build 117

[下载安装包和 SHA-256 清单 / Download both installers and checksums](https://mega.nz/folder/PfIDSaSZ#ZcRokP34or9J0JofsIgrEA)

## 简体中文

- 修复完全退出游戏后读档，机器人重启界面可能缺少 YES 和 NO 的问题。鹦鹉和泡泡的头像与偏好文字垂直对齐。泡泡选项在简体中文下显示「一键切换发射泡泡」，其余语言显示「ONE-TAP BUBBLE TOGGLE」。
- 保留泡泡的后坐力修复。开启角色偏好后，使用技能时不会同时发射武器。
- Android 沿用原包名和签名，versionCode 为 3000117。iOS 构建号为 117，保留横屏比例和系统弹窗方向修复，安装前需重新签名。存档协议仍为 3004。
- Windows 游戏运行器通过 14 项测试，包括新旧存档跨进程载入、30 帧和 60 帧下的触摸选择以及中英文菜单绘制。两端均未进行手机实测。

## English

- Robot’s reboot screen now restores both YES and NO when continuing a saved run after closing the game. The Parrot and Bubbles portraits align with their preference labels. Bubbles uses “一键切换发射泡泡” in Simplified Chinese and “ONE-TAP BUBBLE TOGGLE” in all other languages.
- Bubbles keeps the desktop recoil and suppresses weapon fire while the ability mode is active.
- Android retains the signing identity and package name with versionCode 3000117. iOS build 117 retains the landscape and alert orientation fixes and requires re-signing. Save format 3004 is unchanged.
- Fourteen Windows VM cases passed, including cross-process Continue with old and new saves, 30 and 60 Hz touch input, and menu rendering in both languages. Neither build was tested on a phone.

## SHA-256

Check the IPA before re-signing it.

~~~text
bd06c2680febc26ce448b423f807ec77829c17f64ec9745aab666eadfcab4254  NuclearThrone.NTTE-NTUF-Android-2.1.11-build117.apk
1584878f1fcd9a969a8519c10f33fc4f3825d64fd6bf77d1fe5d209f17fb61c5  NuclearThrone.NTTE-NTUF-iOS-2.1.11-build117.ipa
~~~

## Regression coverage

The reboot buttons now use the static button constructor and their own sprites. The owner repairs a missing choice until the first decision commits. A Windows test reproduced the blank divider by making the menu factory unavailable. This tests a failure path and does not establish the exact trigger on a phone.

Run the resume tests in separate processes using the Windows smoke runner. Supply `--ntte-full-smoke` with `--ntte-full-case=FrontierBluescreenUI218ResumeYes30Tests` and `--robot-write`. Copy the resulting `robot-checkpoint.dat` into an isolated game working directory. Use `--robot-read` with the same case or `FrontierBluescreenUI218ResumeNo60Tests`. Adding `--robot-nomenu` removes the generic menu factory and retires one child during the prompt. Check `robot-choices.png`, the accepted choice, and the final destination or game-over state.

The package checks cover the retained iOS runner, landscape viewport, device orientations, ZIP integrity, Android v1/v2 signatures, signing certificate, package metadata and 16 KB native library alignment. On phones, test Continue after fully closing the app, tap both choices in separate runs and scroll to the final two preference rows.
