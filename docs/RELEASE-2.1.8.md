# NTTE + NTUF 2.1.8 · build 113

## 简体中文

- 修复水晶之心弹丸撞墙后展开巢穴时，大井盖创建失败导致游戏崩溃的问题。
- 修复 Y.V. 豪宅内发射火箭的敌人（Jock）在中距离不攻击的问题。火箭攻击的最短距离从 96 降至 64。
- 从存档继续游戏后触发机器人复活时，恢复重启界面的 YES／NO 选项。
- 优化清关敌人判定。敌人数量达到判定条件时提前结束扫描，待生成的敌人和警察援军仍按原规则计入。

Windows VM 专项测试复现了旧版井盖报错，并覆盖了缺失地板、火箭攻击的距离与遮挡，以及敌人、援军在同一帧发生变化时的清关判定。在 360 个实例的密集测试场景中，常用清关检查所访问的实例从 360 个降至 1 个。机器人续局后的 YES 和 NO 分别通过 Windows VM 的 30／60 帧回归测试。 本轮验证范围记录在[验证记录](VALIDATION.md)。

Android 版本代码为 3000113。iOS build 113 需要重新签名。存档协议保持 3004。

## English

- Fixed a crash in large manhole creation when a Crystal Heart projectile hits a wall and adds a Lair section.
- Fixed Jock in Y.V.'s Mansion failing to fire rockets at midrange. The minimum distance for a rocket attack is now 64 instead of 96.
- Restored the YES/NO choices on Robot's reboot screen when the reboot is triggered after loading a saved run.
- Reduced enemy scans during room-clear checks. The scan ends as soon as enough hostiles are found, with the existing rules for pending enemies and police reinforcements.

Focused Windows VM tests reproduced the old manhole crash and covered missing floor tiles, Jock's rocket range and line of sight, and same-frame updates to enemies and reinforcement reservations. In a crowded test scene with 360 candidates, the usual room-clear check visited one candidate instead of 360. Windows VM regression tests exercised YES at 30 FPS and NO at 60 FPS after loading a Robot checkpoint. See the [validation notes](VALIDATION.en.md).

Android versionCode is 3000113. iOS build 113 requires re-signing. The save protocol remains 3004.

## Downloads

Both installers and the checksum file passed complete MEGA readback verification. [Download from MEGA](https://mega.nz/folder/PfIDSaSZ#ZcRokP34or9J0JofsIgrEA)

- Android APK, 305960922 bytes. SHA-256 `104ceca2c37cb1a22bcfd12d4e4a485805c43f6af8fa947be190b2f267c299ea`
- iOS IPA, 213169348 bytes. SHA-256 `289ce7530ee643b316763a7c7a988660a66e1c68f88f4cf47bcd6c28ead9cb78`

Checksums are listed in `SHA256SUMS-NTTE-NTUF-2.1.8.txt`. See [third-party notices](../THIRD_PARTY_NOTICES.md).
