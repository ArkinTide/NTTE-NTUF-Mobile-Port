# Nuclear Throne: NTTE + Uncharted Frontier — Mobile Port

[简体中文](README.md) | [English](README.en.md)

NTTE 与 **Uncharted Frontier（NTUF）1.0.3.3** 的 Android／iOS 移植源码，保留 Undergrowth、Details+ 和简体中文。当前版本 **2.1.13**，内部构建 **119**。

安装包的 SHA-256 见 [2.1.13 发布说明](docs/RELEASE-2.1.13.md)。iOS 用户请先校验再重新签名。GitHub 提供文本源码和版本说明。

## 本次修复

- Android 和 iOS 启动时默认横屏。iOS 保留系统弹窗的方向兼容处理。
- 1-3 的大鱼头骨被击碎后固定掉落一块骨头，无论此前献祭了几块。成功召唤大鱼时不会额外掉落。
- Android 触屏游玩时，开启「音量键控制」后，音量上键切换武器，音量下键使用技能。长按不会因系统重复按键而连续切换。暂停或关闭选项后，音量键交还系统。
- 减少无触摸时的坐标计算、手柄映射重建，以及辅助瞄准和头骨附近的重复碰撞检查。

## 2.1.12 的修复

自定义模式的王冠选择界面已去掉风暴王冠的紫色方框。王冠、闪电和底座保留原来的颜色、大小和位置，锁定时仍显示灰色剪影。

## 2.1.11 的修复

修复完全退出游戏后读档，机器人重启界面可能缺少 YES 和 NO 的问题。鹦鹉和泡泡的头像与偏好文字垂直对齐。泡泡选项在简体中文下显示「一键切换发射泡泡」，其余语言显示「ONE-TAP BUBBLE TOGGLE」。

泡泡的技能后坐力在连续移动更新中保持电脑版 NTUF 的力度。开启角色偏好后，使用技能时会暂停武器攻击。此版本还修正了 Android 安装包对齐、iOS 弹窗方向和横屏画面比例。

## 源码与构建

`project/` 是验收后的共用源码，`platforms/android/` 保存 Android 文本覆盖，
`frontier20/` 保存适配、离线依赖、汉化和原作者文本参考。图片、音频、字体、
图标、商业 Runner、预编译扩展和安装包不进入 Git，须另从作者或授权来源取得。
见[构建说明](docs/BUILDING.md)、[源码规则](docs/SOURCE_ONLY.md)和
[参考源码恢复](frontier20/SOURCE_REPRODUCTION.md)。

保留[许可证](LICENSE)和[第三方鸣谢](THIRD_PARTY_NOTICES.md)。本项目是非官方移植。
历史版本 [2.1.12](docs/RELEASE-2.1.12.md) · [2.1.11](docs/RELEASE-2.1.11.md) · [2.1.10](docs/RELEASE-2.1.10.md)、[2.1.9](docs/RELEASE-2.1.9.md)、[2.1.7](docs/RELEASE-2.1.7.md)、[2.0.2](docs/RELEASE-2.0.2.md)、[2.0.0](docs/RELEASE-2.0.0.md)。
