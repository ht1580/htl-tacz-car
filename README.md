<img align="right" width="120" src="gallery/s30/predator.png" alt="赛季猎标">

# Apex Legends Arsenal

为 TaCZ 制作的《Apex 英雄》武器与标志性皮肤系列。当前收录 C.A.R. 冲锋枪、原皮与八款独立皮肤。

**[下载完整安装包](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-arsenal-s30/Apex-Legends-Arsenal-MC1.20.1.zip)** · [实机视频](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-arsenal-s30/Arsenal-S30-gameplay.mp4) · [离线对照页与截图](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-arsenal-s30/Arsenal-S30-review.zip) · [动态猎标](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-arsenal-s30/S30-Predator.png)

![原皮 C.A.R.](gallery/s30/factory.png)

## 安装

测试环境为 Minecraft Java 1.20.1、Forge 47.4.23、TaCZ 1.2.0-hotfix2 和 TaCZ Mesh Loader 0.3.0。请另行安装这些依赖。

1. 退出游戏。升级时备份并移走实例目录中的旧版 `mods/htltacz-*.jar`、`mods/arsenalcore-*.jar` 和 `tacz/htl_arms/`。不要直接覆盖旧枪包。
2. 将完整安装包解压到当前实例根目录，确认其中包含 `mods/htltacz-0.1.0.jar`、`mods/arsenalcore-0.1.0.jar` 与 `tacz/htl_arms/gunpack.meta.json`。
3. 进入创造模式搜索 C.A.R.。服主和玩家应使用相同版本。回退时一起移出新版的两个模组和枪包，再恢复配套备份。

本仓库提供发布说明、实机预览和校验记录。请从 [Release](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.0-arsenal-s30) 下载完整包。GitHub 自动生成的 Source code 压缩包不含游戏模组。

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

## 实测与限制

[254 项单机检查](TESTS-S30.txt)全部通过。视频为隔离实例实录，约 51 秒，1600 × 900、30 fps，音轨振幅降至录音的 2%。[对照包](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-arsenal-s30/Arsenal-S30-review.zip)含 74 张新版截图、1 张修复前对照图及 6 段实机录音。解压后打开 index.html 选择配色、视角或查看音频包络、频段能量及频谱。播放器默认音量 2%。

同一测试世界总音量 20%、玩家音量 100%，取每段开火起音后 680 毫秒测量。

| 项目 | 原皮 | 神话 | 进化神话 | UMP45 | MP5A5 | UZI |
|---|---:|---:|---:|---:|---:|---:|
| 响度（LUFS） | −22.9 | −22.4 | −22.6 | −22.2 | −22.4 | −22.5 |
| 真峰值（dBTP） | −15.0 | −13.2 | −14.1 | −12.4 | −12.2 | −13.9 |

猎标按参考图重绘，由七条 RUI 曲线驱动。枪声为分轨重混，开火保护仅覆盖本模组本地第一人称。多人联机、其他音效叠加和不同设备的输出尚未全面验证。

[附件校验值](SHA256SUMS.txt) · [上一版 V3](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.0-sight-v3)

非官方玩家作品。相关商标与第三方素材归各自权利人所有。本项目与 EA、Respawn、Mojang、Microsoft 及 TaCZ 团队无隶属关系。
