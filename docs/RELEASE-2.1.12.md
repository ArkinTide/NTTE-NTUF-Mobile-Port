# NTTE + NTUF 2.1.12 · build 118

[安装包与校验清单 / Download both installers and checksums](https://mega.nz/folder/PfIDSaSZ#ZcRokP34or9J0JofsIgrEA)

## 简体中文

- 自定义模式的王冠选择界面已去掉风暴王冠的紫色方框。王冠、闪电和底座保留原来的颜色、大小和位置，锁定时仍显示灰色剪影。
- Android 沿用原包名和签名，versionCode 为 3000118。iOS 构建号为 118，安装前需重新签名。存档格式仍为 3004。
- 从两个安装包中提取的风暴王冠图标均通过逐像素检查。8 项 Windows 运行器测试通过，涵盖王冠选择与解锁、角色偏好、机器人读档、泡泡技能和更新检查。未经手机实测。

## English

- The Crown of Storms now has a transparent background in the Custom mode crown picker. The crown, lightning and base keep their original colors, size and position. The locked silhouette is unchanged.
- Android retains the package name and signing identity with versionCode 3000118. Re-sign iOS build 118 before installing. The save format remains 3004.
- Both packaged sprites passed pixel checks. Eight Windows runner cases passed, covering crown selection and unlocks, character preferences, Robot Continue, Bubbles and update checks. Neither build was tested on a phone.

## SHA-256

Check the IPA before re-signing it.

~~~text
09d154e688dbdc827eac8ae999cf7dcbdccb8b574006b47cb1fe5a97b265a509  NuclearThrone.NTTE-NTUF-Android-2.1.12-build118.apk
c52826503e502714d67b62af498623739083ee333ff0781f86370d14816be17f  NuclearThrone.NTTE-NTUF-iOS-2.1.12-build118.ipa
~~~

## Rebuilding the icon

After restoring the original NTUF art, run `generate_frontier_menu_art.py` under `frontier20/tools` and then run it again with `--check`. Apply the menu hooks before compiling. The generator checks the decoded upstream pixel hash and clears only the two purple background swatches in the unlocked frame. All 466 foreground pixels stay in their original positions. The locked frame is still generated from the transparent Idle sprite.
