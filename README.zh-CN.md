# Nuclear Throne: NTTE + Uncharted Frontier — Mobile Port

[简体中文](README.md) | [English](README.en.md)

NTTE 与 **Uncharted Frontier（NTUF）1.0.3.3** 的 Android／iOS 移植源码，保留 Undergrowth、Details+ 和简体中文。当前版本 **2.1.8**，内部构建 **113**。

从 [MEGA 下载文件夹](https://mega.nz/folder/PfIDSaSZ#ZcRokP34or9J0JofsIgrEA) 获取 APK／IPA，并核对 `SHA256SUMS-NTTE-NTUF-2.1.8.txt`。GitHub 分发文本源码及版本说明；iOS 包需要自行重新签名。见 [2.1.8 说明](docs/RELEASE-2.1.8.md)。

## 本次修复

修复巢穴井盖崩溃、Y.V. 豪宅敌人的火箭攻击，以及读取存档后机器人复活时缺失的 YES／NO 选项。减少清关判定扫描的实例数量。

## 源码与构建

`project/` 是验收后的共用源码，`platforms/android/` 保存 Android 文本覆盖，
`frontier20/` 保存适配、离线依赖、汉化和原作者文本参考。图片、音频、字体、
图标、商业 Runner、预编译扩展和安装包不进入 Git，须另从作者或授权来源取得。
见[构建说明](docs/BUILDING.md)、[源码规则](docs/SOURCE_ONLY.md)和
[参考源码恢复](frontier20/SOURCE_REPRODUCTION.md)。

保留[许可证](LICENSE)和[第三方鸣谢](THIRD_PARTY_NOTICES.md)。本项目是非官方移植。
历史版本 [2.1.7](docs/RELEASE-2.1.7.md)、[2.0.2](docs/RELEASE-2.0.2.md)、[2.0.0](docs/RELEASE-2.0.0.md)。
