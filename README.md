<img align="right" width="120" src="gallery/s30/predator.png" alt="赛季猎标">

# Apex Legends Arsenal

为 TaCZ 制作的《Apex 英雄》武器与标志性皮肤系列。当前收录 C.A.R. 冲锋枪、原皮与八款独立皮肤。

**[下载主模组、前置 Core 与枪包](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-arsenal-front-rui/Apex-Legends-Arsenal-Front-RUI-MC1.20.1.zip)** · [154 张实机对照图与离线页面](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-arsenal-front-rui/Arsenal-Front-RUI-review.zip) · [校验值](SHA256SUMS.txt)

## 必装前置 · Minecraft Java 1.20.1

**Arsenal Core 是必装前置，已随安装包提供。** Forge、TaCZ 和客户端的 Mesh Loader 需要另装。下表列出实测版本。

| 组件 | 安装位置 | 获取方式 |
|---|---|---|
| Forge 47.4.23 | 客户端及服务端的游戏加载器 | [Forge 下载页](https://files.minecraftforge.net/net/minecraftforge/forge/index_1.20.1.html) |
| TaCZ 1.2.0-hotfix2 | 客户端及服务端的 `mods/` | [CurseForge 下载页](https://www.curseforge.com/minecraft/mc-mods/timeless-and-classics-zero/files/10115732) |
| TaCZ Mesh Loader 0.3.0 | 客户端的 `mods/`，用于显示网格模型 | [Modrinth 下载页](https://modrinth.com/mod/tacz-mesh-loader/version/0.3.0) |
| Arsenal Core 0.1.0 | 客户端及服务端的 `mods/` | 安装包已含 `arsenalcore-0.1.0.jar`，保留一份即可 |

## 安装与升级

1. 退出游戏并停服。选中当前实例目录，先备份，再移出旧的 `mods/htltacz-*.jar`、`mods/arsenalcore-*.jar` 和 `tacz/htl_arms/`。保留其他枪包。
2. 装好表中的外部前置。下载 **Apex-Legends-Arsenal-Front-RUI-MC1.20.1.zip**，解压到实例根目录。GitHub 自动生成的 Source code 压缩包不含模组。
3. 确认 `mods/htltacz-0.1.0.jar`、`mods/arsenalcore-0.1.0.jar` 和 `tacz/htl_arms/gunpack.meta.json` 都在对应位置。启动后在创造模式搜索 C.A.R.。

**旧版用户也要替换同名主模组。** 本版网络协议从 4 升至 5，客户端和服务端应使用同一发布包。需要回退时，一起恢复旧的两个 JAR 和枪包。独立多人服务器尚未实测。

## 枪口稳定器与激光

打开 TaCZ 改装界面，点击左上角的 **前端** 按钮。模式保存在每一把枪上。

- **二选一** 为默认模式，同一时间只能装备激光器或稳定器。
- **双装** 允许同时安装两件。可按任意顺序安装，切回二选一前需要先取下一件。双装是模组扩展玩法。

| 原皮 · 紫色方管与激光 | 进化神话 · 金色圆管与激光 |
|---|---|
| ![原皮双装](gallery/front/factory.png) | ![进化神话双装](gallery/front/dual.png) |
| **神话 · 机瞄读数** | **进化神话 · 1× HCOG** |
| ![机瞄](gallery/front/iron.png) | ![外接瞄具](gallery/front/hcog.png) |

持枪时在枪身查看弹药。机瞄时读数移到照门，外接瞄具接管后改在镜框显示。开镜过渡期间隐藏重复分划。两种神话形态都有击杀反馈，击杀次数不会将普通神话自动变成进化神话。

主实例和隔离实例分别通过 151 项配件检查。此前的瞄具专项通过 99 项检查。实机对照包解压后打开 index.html，可查看 66 张配件图和 88 张瞄具、弹药及模拟击杀事件截图。连续开火时的枪口烟焰尚未逐帧验证。

## 武器与皮肤

| 普通神话 | 进化神话 |
|---|---|
| ![普通神话](gallery/s30/mythic.png) | ![进化神话](gallery/s30/evolved.png) |
| **物品栏** | **进化检视** |
| ![测试背包](gallery/s30/inventory.png) | ![检视](gallery/s30/inspect.png) |
| **开镜** | **击杀特效** |
| ![经典瞄具](gallery/s30/ads.png) | ![击杀](gallery/s30/kill.png) |

- 默认原皮。普通神话和进化神话各有原色、赤红、鎏金、紫晶四件。两种形态分别绑定模型、动作、特效和音效，普通神话已恢复眼球转动与瞳孔变化。
- 电槌和加速器共用即用配件槽，皮肤独立安装。旧空投版会迁移到同一把枪。使用 TaCZ 的开火模式键切换电槌弹效。
- 默认 B 选择轻型或重型弹药，每组 60 发。按 R 换弹，装有电槌时可从另一弹种补足弹匣。紫色弹匣容量 30 发。
- [Arsenal Core](ARSENAL-CORE.md) 提供装卸、粒子、动画贴图和分层声音支持。请保留两个 JAR，主模组的注册 ID 沿用 htltacz。

## 上一版 S30 实测记录

[上一版实机视频](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-arsenal-s30/Arsenal-S30-gameplay.mp4) · [动态猎标](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-arsenal-s30/S30-Predator.png)

[254 项单机检查](TESTS-S30.txt)全部通过。视频为隔离实例实录，约 51 秒，1600 × 900、30 fps，音轨振幅降至录音的 2%。[对照包](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-arsenal-s30/Arsenal-S30-review.zip)含 74 张新版截图、1 张修复前对照图及 6 段实机录音。解压后打开 index.html 选择配色、视角或查看音频包络、频段能量及频谱。播放器默认音量 2%。

同一测试世界总音量 20%、玩家音量 100%，取每段开火起音后 680 毫秒测量。

| 项目 | 原皮 | 神话 | 进化神话 | UMP45 | MP5A5 | UZI |
|---|---:|---:|---:|---:|---:|---:|
| 响度（LUFS） | −22.9 | −22.4 | −22.6 | −22.2 | −22.4 | −22.5 |
| 真峰值（dBTP） | −15.0 | −13.2 | −14.1 | −12.4 | −12.2 | −13.9 |

猎标按参考图重绘，由七条 RUI 曲线驱动。枪声为分轨重混，开火保护仅覆盖本模组本地第一人称。多人联机、其他音效叠加和不同设备的输出尚未全面验证。

[本版发布页](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.0-arsenal-front-rui) · [上一版 S30](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.0-arsenal-s30) · [早期 V3](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.0-sight-v3)

非官方玩家作品。相关商标与第三方素材归各自权利人所有。本项目与 EA、Respawn、Mojang、Microsoft 及 TaCZ 团队无隶属关系。
