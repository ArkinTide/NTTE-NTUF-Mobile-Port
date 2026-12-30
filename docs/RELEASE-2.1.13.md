# NTTE + NTUF 2.1.13 · build 119

## 简体中文

- Android 和 iOS 启动时默认横屏。iOS 保留系统弹窗的方向兼容处理。
- 1-3 的大鱼头骨被击碎后固定掉落一块骨头，无论此前献祭了几块。成功召唤大鱼时不会额外掉落。
- Android 触屏游玩时，开启「音量键控制」后，音量上键切换武器，音量下键使用技能。长按不会因系统重复按键而连续切换。暂停或关闭选项后，音量键交还系统。
- 减少无触摸时的坐标计算、手柄映射重建，以及辅助瞄准和头骨附近的重复碰撞检查。

Android 沿用原包名和签名，versionCode 为 3000119。iOS 构建号 119，请在重新签名前核对文件。存档格式仍为 3004。

## English

- Android and iOS start in landscape. iOS keeps the existing rotation handling for system alerts.
- Breaking the Big Fish skull in 1-3 drops exactly one Bone, regardless of prior donations. Summoning Big Fish does not give an extra Bone.
- With Volume Controls enabled during Android touch gameplay, **Volume Up swaps weapons** and **Volume Down uses the active ability**. Holding a key no longer repeats a toggle. Pausing or switching the option off restores system volume control.
- Reduced touch polling, controller remapping and collision checks for aim assist and the skull.

Android retains the previous signing identity and package name (versionCode 3000119). Verify iOS build 119 before re-signing it. The save format remains 3004.

## 验证 / Validation

16 项静音 Windows 测试及 Java 按键模拟通过。安卓签名、扩展注册、原生库对齐和 iOS 包结构已检查。未在手机上实测。 / 16 muted Windows runner tests and the Java key-event harness passed. APK signatures, input registration, native library alignment and the IPA structure were checked. Neither package was tested on a phone.

## SHA-256

~~~text
c3aef00f46fe4de5808b4d20dcb8ed2a4ce39bae5ce5bc4bb38ffb23504da4eb  NuclearThrone.NTTE-NTUF-Android-2.1.13-build119.apk
62a9c88963f7a190df2b9a3fab5d822c024bb1dd0329b22cf46fe9a490f1c406  NuclearThrone.NTTE-NTUF-iOS-2.1.13-build119.ipa
~~~

历史版本下载目录 / Previous releases: [MEGA](https://mega.nz/folder/PfIDSaSZ#ZcRokP34or9J0JofsIgrEA)
