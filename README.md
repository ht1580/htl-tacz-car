# HTL C.A.R. for TaCZ

Minecraft Java 1.20.1 · Forge · C.A.R. 地面版与空投版 · V3 实机测试版

[**下载完整安装包**](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-sight-v3/HTL-CAR-V3-MC1.20.1-Forge.zip)　[**观看射击演示**](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-sight-v3/CAR-v3-shot-review.mp4)　[全部测试截图](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-sight-v3/HTL-CAR-V3-screenshots.zip)　[发布页](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.0-sight-v3)

![进化形态第一人称实机画面](gallery/evolved.png)

## 安装

测试环境为 Minecraft 1.20.1、Forge 47.4.23、TaCZ 1.2.0-hotfix2 和 TaCZ Mesh Loader 0.3.0。请先安装上述前置。前置、启动器及游戏本身均需另备。

1. 退出游戏。更新前备份旧版 `mods/htltacz-*.jar` 与 `tacz/htl_arms/`，把旧版移出实例。
2. 将 [HTL-CAR-V3-MC1.20.1-Forge.zip](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-sight-v3/HTL-CAR-V3-MC1.20.1-Forge.zip) 解压到当前游戏实例目录。开启版本隔离时，请选择已经有 `mods` 文件夹的版本目录。
3. 确认存在 `mods/htltacz-0.1.0.jar` 与 `tacz/htl_arms/gunpack.meta.json`，启动后在创造模式查找 C.A.R.。

完整包已经包含 JAR。单独下载 [JAR](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-sight-v3/htltacz-0.1.0.jar) 不含枪包资源。GitHub 自动生成的 Source code 压缩包仅包含本仓库的说明、预览和校验文件。

## V3 实测

调整了七种瞄具状态下准点与镜框的相对位置、镜框弹量条、射击时枪身与准心的跟随，以及点射和连发的声音衔接。B 键切换轻重弹药，N 键切换适用的即用配件弹效。

| 开镜与弹量 | 低弹量 |
|---|---|
| ![开镜](gallery/digital.png) | ![低弹量](gallery/low.png) |
| **改装** | **检视** |
| ![改装](gallery/refit.png) | ![检视](gallery/inspect.png) |

[查看七组瞄具对照大图](gallery/comparison.png) · [下载 152 张游戏截图和 1 张对照图](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-sight-v3/HTL-CAR-V3-screenshots.zip)

| 视频 | 时长 | 内容 |
|---|---:|---|
| [射击演示](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-sight-v3/CAR-v3-shot-review.mp4) | 27 秒 | 实机画面，按射击事件重建枪声，试听振幅为 2% |
| [瞄具切换](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-sight-v3/optics.mp4) | 20 秒 | 七种瞄具状态，静音 |
| [普通形态](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-sight-v3/refit.mp4) | 27 秒 | 改装、横移点射、连发、空仓与换弹，静音 |
| [进化形态](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-sight-v3/receiver.mp4) | 49 秒 | 检视、射击、换弹与动作过渡，静音 |

单机 1600 × 900 自动测试通过 263 项，失败 0 项。瞄准跟随依据客户端弹丸生成方向，远距离弹着和联机延迟尚未验证。变倍镜占屏比例、进化换弹收尾的短暂横滚和快速点射的首发音效判定仍有改进空间。

[校验所有发布附件的 SHA-256](SHA256SUMS.txt)

本项目为非官方玩家作品，与 EA、Respawn、Mojang、Microsoft 及 TaCZ 团队无隶属关系。相关名称、商标与第三方素材归各自权利人所有。
