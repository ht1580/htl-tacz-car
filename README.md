<img align="right" width="120" src="gallery/s30/predator.png" alt="赛季猎标">

# Apex Legends Arsenal

为 TaCZ 制作的《Apex 英雄》武器包。**Minecraft Java 1.21.1 · NeoForge 21.1.268 · Java 21**。0.1.17 已整合 [Quietmirror Opt13](https://github.com/Quietmirror/htl-tacz-car-opt4/tree/6cddee330f91f399c16537e2b649bd2beaa2614c)。不要再装旧版补丁。

## 0.1.17 · 八把武器与 76 款皮肤

**[下载 0.1.17 完整 ZIP · 867.8 MiB](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.17-arsenal-neo121-full/Apex-Legends-Arsenal-0.1.17-Opt13.zip)**　[发布说明](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.17-arsenal-neo121-full) · [校验值](SHA256SUMS.txt) · [测试报告](docs/0.1.17/REPORT.md)

C.A.R.、VK-47 平行步枪、复仇女神、电冲、R-99、小帮手、专注和和平捍卫者。共 8 把枪、76 款可装卸皮肤、5 种弹药。图标、皮肤与即用配件均在 **Apex Legends Arsenal** 创造标签内。

1. 下载 `Apex-Legends-Arsenal-0.1.17-Opt13.zip`。解压到新目录，不是 GitHub 自动生成的 Source code，也不要将外层 ZIP 放进 `mods/`。
2. 用支持 mrpack 的启动器导入根目录的 `Arsenal-0.1.17-Opt13-Client.mrpack`，**新建独立实例**。含 11 个 JAR 和 1,809 份枪包文件。客户端、Java、游戏、加载器、光影和账号不随包分发。
3. 已有实例升级：退出并备份。整体替换旧主模组、旧版 Acoustics 与整个 `tacz/htl_arms/`，其余依赖按[安装与回退](skills/tacz-arsenal-0117/references/client.md)核对。不能叠装、不能只替换 JAR。不要把全套客户端模组直接装进独立服。
4. 跨设备接手：解压后保留 `.agents/` 和 `skills/`。让 Codex 或 Claude 打开含 AGENTS.md 的目录，说“继续”。要先得到设备使用者许可，再进行相应检查、安装或测试。另附 432 张实机截图，解压后打开 `QA/index.html` 对照。不含私人开发工程。

**0.1.17 已知问题（列入 0.1.18）**：小帮手开火时枪口上扬不明显；和平捍卫者的进化神话皮检视缺少小型护盾电池，弹道不易看见，退镜转腰射后仍会短暂保留收束；专注的枪声仍需调整。

### 玩法和修正

- **和平捍卫者**：精准收束默认内置，不占槽。TaCZ 切换开火模式键开关；旧枪上的命名收束器可取回一次。四角腰射，开镜三段向内变青；实测每发 9 颗，半角 4.620° → 3.927° → 3.003° → 2.079°，关闭后回到 4.620°。修正拉栓时整套枪和手翻转。
- **小帮手**：四线空心腰射、机瞄圆环；装镜后不再重叠。修正增压和命中反馈边界。**专注**：分离起转、停火、同型切枪和服务端时间，检查三紫与独立涡轮不叠加。
- **平行**：散热器、重金属、过热、最高段位重新匹配灯色。修正击杀已升级但网格仍用零杀底图；只预取当前外观下一档的 PBR 图，不重建整套动作。路怒进化单独调暖色。
- **兼容性**：Opt13 仅优化符合条件的静态网格与动画解析，保留未知资源和动态变形回退。同一运行文件集 31 次独立启动通过记录检查，覆盖 84 种外观、两种光影状态与实装回读。 不能把通过检查等同于所有设备提速或完整还原。

[装配、配方和弹量](skills/tacz-arsenal-0117/references/three-guns.md) · [实测明细](docs/0.1.17/RESULTS.csv) · [性能对照](docs/0.1.17/BENCHMARK.md) · [原版参照](docs/0.1.17/REFERENCES.md) · [接手 Skill](skills/tacz-arsenal-0117/SKILL.md) · [验收与停止标准](skills/tacz-arsenal-0117/references/verification.md) · [故障定位](skills/tacz-arsenal-0117/references/diagnostics.md)

### 运行环境、前置和间接依赖

这是来源表，不是第二份下载清单。11 个 JAR 以[运行清单](skills/tacz-arsenal-0117/references/runtime.sha256)为准。

| 下载（点击组件名） | 安装位置 | 依赖与用途 |
|---|---|---|
| [64 位 Java 21](https://adoptium.net/temurin/releases/?version=21) · [Minecraft Java 1.21.1](https://www.minecraft.net/en-us/download) | 双端运行环境 | 启动器已有对应 Java 无需另装 |
| [NeoForge 21.1.268](https://maven.neoforged.net/releases/net/neoforged/neoforge/21.1.268/neoforge-21.1.268-installer.jar) | 双端，安装到 1.21.1 | 依赖上行环境，安装器不放进 mods |
| [TaCZ 1.2.0-hotfix2](https://modrinth.com/mod/timeless-and-classics-zero/version/ynVt8gti) | 双端 mods | 选择 NeoForge 版；下列组件均使用该版游戏与加载器 |
| [Arsenal Core 0.1.1](https://github.com/ht1580/arsenal-core/releases/download/v0.1.1-neoforge-1.21.1/arsenalcore-0.1.1-mc1.21.1-neoforge.jar) | 双端 mods | 需要 TaCZ，提供公共逻辑。不要替换成 Forge 0.1.0 |
| [Arsenal Acoustics 0.1.4（随包）](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.17-arsenal-neo121-full/Apex-Legends-Arsenal-0.1.17-Opt13.zip) | 客户端 mods | 声音前置，依赖 TaCZ 1.2.x。使用本体时必装；不是 Core 的替代品 |
| [TaCZ Mesh Loader 0.3.0](https://modrinth.com/mod/tacz-mesh-loader/version/br1MuS1v) | 客户端 mods | 依赖 TaCZ，枪模显示必需 |
| **[Apex Legends Arsenal 0.1.17 · Opt13](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.17-arsenal-neo121-full/Apex-Legends-Arsenal-0.1.17-Opt13.zip)** | 导入内层 mrpack 到新实例 | 11 个 JAR + 1,809 份枪包文件；含本表所有模组，不含游戏或加载器 |
| [HT Input 1.2.0](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.17-arsenal-neo121-full) | 客户端 mods | 双键、滚轮、轮盘、FPS、两位小数灵敏度、120 FOV 滑块；叠加 Lurch 需搭配本包 Axle |
| [HT FOV 1.2.0](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.17-arsenal-neo121-full) | 客户端 mods | 投影和 4:3 拉伸，TaCZ 可选；模组 ID 为 apexfovmdh |
| [HT Optics 1.0.0](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.17-arsenal-neo121-full) | 客户端 mods | 依赖 TaCZ 1.2.x，不依赖武器包；设置页用 Cloth Config |
| [HT Speed 1.0.0](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.17-arsenal-neo121-full) | 客户端 mods | 右上角显示水平速度 block/s，无其他模组前置 |
| [Axle 1.2.0-alpha.29-htl.5](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.17-arsenal-neo121-full) | 使用身法时双端 mods | Unikon 的 MIT 项目，HTL 适配版；替换旧版，不与原版并装 |
| [Cloth Config 15.0.166](https://modrinth.com/mod/cloth-config/version/hKRoaPL6) | 客户端 mods，可选 | NeoForge 版。用于 TaCZ 设置界面，包括枪声强度与开镜准心颜色 |
| TaCZ 内置库 | 无需另装 | BCEL 6.6.1、Commons Math 3.6.1、LuaJ Core/JSE 3.0.8-figura、Simple Bedrock Model 2.6.4 |

对应源码：[TaCZ](https://github.com/MCModderAnchor/TACZ/archive/3d994ee93683a0e6f6234bb07b49bd1fb26e26a2.zip) · [TaCZ 源码 JAR](https://cdn.modrinth.com/data/SzzJttH8/versions/ynVt8gti/tacz-neoforge-1.21.1-1.2.0-hotfix2-sources.jar) · [Mesh Loader](https://github.com/VellEagle/TacZMeshLoader/archive/acd6dfeff768bea743229a976d6154983a147ae1.zip) · [Cloth Config](https://github.com/shedaniel/ClothConfig/archive/ac2c6f03f4a4a7886f19421a4bc8c171697c464f.zip)。第三方组件说明与许可位于 mrpack 的 `overrides/Arsenal-Info/`。

### 可选光影

**光影选装，默认不启用。** 在独立实例的 `mods/` 中放 NeoForge 1.21.1 版 [Iris 1.8.12](https://modrinth.com/mod/iris/version/t3ruzodq) 和 [Sodium 0.6.13](https://modrinth.com/mod/sodium/version/Pb3OXVqC)。把 [Complementary Reimagined r5.10.1](https://modrinth.com/shader/complementary-reimagined/version/fokAwHpM) 的 ZIP 原样放进 `shaderpacks/`，按需把[轻量预设](docs/0.1.17/ComplementaryReimagined_r5.10.1.zip.txt)与它并排放置。先备份原有配置，再选 RP Support → labPBR（RP_MODE=3）。预设不在 mrpack 中。

其他光影要支持第一人称手持物的法线、材质和自发光通道；仅支持方块 PBR、泛光或水面倒影并不足够。此预设关闭方块镜面反射以减轻负担。枪口和枪身向邻近方块的局部补光是本模组的效果，不是光追、完整倒影或永久世界光源。

### 旧版入口

[0.1.16 Opt4 交接测试版](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.16-arsenal-neo121-full) · [原说明与清单](https://github.com/ht1580/htl-tacz-car/blob/54ce178330f4412a6814105631f83e6f919b48fc/README.md) · [原技能](skills/tacz-arsenal-0116/SKILL.md)。这些版本独立保留，不能混装。

---

## 历史版本 · 0.1.15 NeoForge 1.21.1

**下方的 Full.zip 安装方法和历史实测只针对 0.1.15，不用于0.1.16 / 0.1.17 包。** 该版有 R-99、电冲、C.A.R.、VK-47 平行步枪、复仇女神五把武器及 48 件皮肤。

**[下载 0.1.15 完整包](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.15-arsenal-neo121-full/Apex-Legends-Arsenal-0.1.15-NeoForge-1.21.1-Full.zip) · [发布说明](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.15-arsenal-neo121-full)**　安装请下载 Full.zip，不要下载 GitHub 自动生成的 Source code。下面的模组已随包提供；Java、Minecraft、NeoForge 和可选光影另装。

**从 0.1.14 升级**：退出游戏并备份实例，移出旧的 Apex Legends Arsenal JAR 和整个 `tacz/htl_arms/`，再换上新版主 JAR 和同名枪包目录。**不能只换 JAR**，原皮 C.A.R. 的模型和动画需要配套更新。其余 10 个 JAR 未变，无需重复安装。其他枪包和个人设置请保留。

### 推荐光影与兼容范围

**不开光影也能玩。** 想保留原版方块风格、又能看清金属和涂层差异，推荐以下实测组合。均为客户端选装，不在完整包中；包内只附设置文件。

| 组件 | 放在哪里 | 用途 |
|---|---|---|
| [Iris 1.8.12](https://modrinth.com/mod/iris/version/t3ruzodq) + [Sodium 0.6.13](https://modrinth.com/mod/sodium/version/Pb3OXVqC) | `mods/` | 两个都用 NeoForge 1.21.1 版 |
| [Complementary Reimagined r5.10.1](https://modrinth.com/shader/complementary-reimagined/version/fokAwHpM) | `shaderpacks/` | 光影 ZIP 保持原名，不要解压 |
| 可选轻量预设 | 从完整包的 `Arsenal-Info/Shader-Preset/` 复制到 `shaderpacks/` | 将 `ComplementaryReimagined_r5.10.1.zip.txt` 与光影 ZIP 并排放置，已有同名设置请先备份 |

在视频设置中启用 Iris 光影，选中 Reimagined，打开光影选项，**RP Support → labPBR (RP Required)**（`RP_MODE=3`）。不要选 Integrated PBR+ 或 seuspbr。预设关闭了方块反射以节省开销；这不影响武器自身的近墙补光。

**其他光影怎么选？** 先确认兼容当前 Iris、游戏版本和 [LabPBR](https://shaderlabs.org/wiki/LabPBR_Implementation_Requirements)，再确认它对**第一人称手持物**读取法线贴图 `_n`、材质贴图 `_s` 及自发光通道。只给方块做 PBR，或只提供泛光、水面倒影的光影，不一定能呈现枪身材质。[Photon](https://modrinth.com/shader/photon-shader) 声明支持 LabPBR，可作为备选，但未用本版逐枪验证。

**反光和倒影不同**：武器会给第一人称附近约 1.85 格内的不透明方块添加局部彩光与高光，不是光追、整枪镜面倒影或永久世界光源。不开光影时可见武器自带效果，不保证完整 PBR。若额外光照模组把能量枪口照成橙色，见包内 `Arsenal-Info/Shader-Preset/README.txt` 的按枪排除说明。

### 前置和安装

| 下载（点击组件名） | 安装位置 | 依赖与用途 |
|---|---|---|
| [64 位 Java 21](https://adoptium.net/temurin/releases/?version=21) · [Minecraft Java 1.21.1](https://www.minecraft.net/en-us/download) | 双端运行环境 | 启动器已有对应 Java 无需另装 |
| [NeoForge 21.1.268](https://maven.neoforged.net/releases/net/neoforged/neoforge/21.1.268/neoforge-21.1.268-installer.jar) | 双端，安装到 1.21.1 | 依赖上行环境，安装器不放进 mods |
| [TaCZ 1.2.0-hotfix2](https://modrinth.com/mod/timeless-and-classics-zero/version/ynVt8gti) | 双端 mods | 选择 NeoForge 版；下列组件均使用该版游戏与加载器 |
| [Arsenal Core 0.1.1](https://github.com/ht1580/arsenal-core/releases/download/v0.1.1-neoforge-1.21.1/arsenalcore-0.1.1-mc1.21.1-neoforge.jar) | 双端 mods | 需要 TaCZ，提供公共逻辑。不要替换成 Forge 0.1.0 |
| [Arsenal Acoustics 0.1.3（随完整包）](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.15-arsenal-neo121-full/Apex-Legends-Arsenal-0.1.15-NeoForge-1.21.1-Full.zip) | 客户端 mods | 声音前置，依赖 TaCZ 1.2.x。使用本体时必装；不是 Core 的替代品 |
| [TaCZ Mesh Loader 0.3.0](https://modrinth.com/mod/tacz-mesh-loader/version/br1MuS1v) | 客户端 mods | 依赖 TaCZ，枪模显示必需 |
| **[Apex Legends Arsenal 0.1.15 · Full](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.15-arsenal-neo121-full/Apex-Legends-Arsenal-0.1.15-NeoForge-1.21.1-Full.zip)** | 解压到实例根目录 | 11 个 JAR + 1,270 份枪包文件；含本表所有模组，不含游戏或加载器 |
| [HT Input 1.2.0](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.15-arsenal-neo121-full) | 客户端 mods | 双键、滚轮、轮盘、FPS、两位小数灵敏度、120 FOV 滑块；叠加 Lurch 需搭配本包 Axle |
| [HT FOV 1.2.0](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.15-arsenal-neo121-full) | 客户端 mods | 投影和 4:3 拉伸，TaCZ 可选；模组 ID 为 apexfovmdh |
| [HT Optics 1.0.0](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.15-arsenal-neo121-full) | 客户端 mods | 依赖 TaCZ 1.2.x，不依赖武器包；设置页用 Cloth Config |
| [HT Speed 1.0.0](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.15-arsenal-neo121-full) | 客户端 mods | 右上角显示水平速度 block/s，无其他模组前置 |
| [Axle 1.2.0-alpha.29-htl.5](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.15-arsenal-neo121-full) | 使用身法时双端 mods | Unikon 的 MIT 项目，HTL 适配版；替换旧版，不与原版并装 |
| [Cloth Config 15.0.166](https://modrinth.com/mod/cloth-config/version/hKRoaPL6) | 客户端 mods，可选 | NeoForge 版。用于 TaCZ 设置界面，包括枪声强度与开镜准心颜色 |
| TaCZ 内置库 | 无需另装 | BCEL 6.6.1、Commons Math 3.6.1、LuaJ Core/JSE 3.0.8-figura、Simple Bedrock Model 2.6.4 |

1. 先装 Minecraft Java 1.21.1、Java 21 和 NeoForge 21.1.268。单机按客户端方式安装。
2. 退出并备份。移走旧版同名 JAR 和旧的 `tacz/htl_arms/`；保留其它枪包。将 ZIP 的 `mods/` 与 `tacz/` 合并至**实例根目录**。不要把 ZIP 整个塞进 mods，也不要混用 Forge 版。
3. 完整客户端一共 11 个 JAR，同名只留一份。专用服务器装主模组、Arsenal Core、TaCZ、`tacz/htl_arms/`；使用 Axle 身法时双端再装相同版本的 Axle。不要把客户端专用组件装到专服。
4. 不覆盖个人设置。推荐视野 120、视野效果 0%、上限 240 FPS，保留自己的鼠标灵敏度。在 TaCZ 设置 → 开镜灵敏度中，将 1× 设为 1.10，开启“所有倍率同步 1× 的 cm/360”；关闭同步可独立设置。滚轮上前进、下跳跃时避免与快捷栏滚动重复绑定。

SHA-256：`0de40a9a078a7cfcb1c3e7a40f29a949718b50ecafd23628ac4a8c2caceebbe1`

对应源码：[TaCZ](https://github.com/MCModderAnchor/TACZ/archive/3d994ee93683a0e6f6234bb07b49bd1fb26e26a2.zip) · [TaCZ 源码 JAR](https://cdn.modrinth.com/data/SzzJttH8/versions/ynVt8gti/tacz-neoforge-1.21.1-1.2.0-hotfix2-sources.jar) · [Mesh Loader](https://github.com/VellEagle/TacZMeshLoader/archive/acd6dfeff768bea743229a976d6154983a147ae1.zip) · [Cloth Config](https://github.com/shedaniel/ClothConfig/archive/ac2c6f03f4a4a7886f19421a4bc8c171697c464f.zip)。许可和原作者见 ZIP 内的 `Arsenal-Info/NOTICES.txt`。

### 0.1.15 更新

- **C.A.R. 原皮换弹**：修复战术换弹和空仓换弹开始时弹匣槽已空的问题。旧匣现在会先留在枪上，随动作拔出，再插入新匣。
- **C.A.R. 神话与进化神话**：两种形态的四套配色分别驱动能量柱、虹膜亮环和附近方块的补光，保留黑色瞳孔与开镜视线。
- **电冲、复仇女神**：增强开火时的蓝色反光，修复关闭光影时部分开火帧墙光消失的问题。连射不会逐发累加亮度。调整近墙高光，保留石英、木板和金属的反光差异。

**验证范围**：NeoForge 1.21.1 隔离单人世界，使用 53 模组组合，分别关闭光影和开启 Complementary Reimagined r5.10.1。每轮 73 项检查通过，合计 230 次客户端开火与集成服务端事件一致。测试覆盖两种换弹、八套 C.A.R. 神话外观的持枪与开镜、近墙补光、距离衰减及玻璃遮挡。未验证所有光影、远程专服或公网延迟。

### 历史版本：[0.1.14](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.14-arsenal-neo121-full) 更新

- **R-99**：新增轻型弹药冲锋枪、16 件皮肤和专用音效。刀刃、革命者、神秘线圈按 1 / 3 / 5 杀改变外观；猛禽系列的推进器尾焰与枪口闪光分别跟随各自挂点。
- **平行步枪**：新增「路怒」即用配件，与同名皮肤分开。每第 5 发获得双倍直击与溅射，击杀后留下 12 秒延时爆炸。
- **枪身和光效**：修正背负姿势、电冲物品栏朝向和开火方块动画、C.A.R. 特殊弹道与声音层。改善枪体曲面、材质分区和近墙反光，电冲与复仇女神采用蓝色枪口放电。

#### 0.1.14 验证范围

- 完整包另加上述 Iris、Sodium 和光影，在隔离客户端测试两把能量枪的 6 种外观及 R-99 实弹对照。无需另装 TaCZ Fixes 才能使用推荐光影。
- 另在扩展模组组合中开关光影复核：8 组常规测试，1,152 发客户端与单机服务端事件一致。密集截图压力测试中两组 R-99 发射间隔超过 120 ms，起音会分段；降低截图频率后六组连射均正常。未覆盖所有光影或远程专服。

### 历史版本：[0.1.9](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.9-arsenal-neo121-full) · 枪身材质、曲面与光影发光

- **枪身反光**：四把枪、32 件皮肤使用的 23 个模型和 46 组材质图更新。分开处理金属、漆面、涂层、握把和灯区；降低斜角高光碎点。未改变三角形数、UV 布局、骨架或底色贴图。
- **快捷栏切枪**：修复预加载后 Iris 会退回 1×1 法线与材质占位图的问题。第一人称曲面保留模型角法线；内置修正只针对 Arsenal 的网格渲染，不接管其他 TaCZ 枪械。
- **光效**：神话 C.A.R. 两种形态的能量管在光影下增加随配色变化的内衬，避免中央透出地面；调整眼部亮度，保留瞳孔纹理。调整电冲与复仇的小型灯区、平行反应皮的分级发光。不向世界放置光源。
- **无光影**：当时的本地适配版 TaCZ Fixes 启用 PBR 时，第一人称枪身可使用主包同一渲染路径。纯完整包仍能运行，未带对应渲染器时不会凭空出现光影效果。

#### 实机复核

在隔离实例以 TaCZ UMP45 为同场参照，对照 0.1.8 与 0.1.9 的日间、夜间、侧光及开镜画面。核对 Iris 自发光开关、快捷栏预载、全皮肤切换、资源重载，并在纯 11 JAR 包复测连射、换弹与重新开镜。53 模组组合仍有第三方枪包路径、可选兼容和地图联网检查日志。未实测远程专服或所有光影包。

### 历史版本：[0.1.8](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.8-arsenal-neo121-full) · 电冲动效、C.A.R. 切弹与弹迹、装配与声音


- **装配槽**：C.A.R. 的电槌和加速器可以共存；平行步枪的加速器和铁砧可以共存。复仇女神保留涡轮。三把枪都另有彩蛋槽，电冲只保留彩蛋槽。C.A.R. 旧加速器保留名称迁移到独立槽。
- **C.A.R.**：轻重弹和干扰器／锤击点共用同一套 0.70 秒切换动作与机械声。彩蛋粒子沿服务器弹迹，去掉随机漂移和近端偏移。叠加电槌时共用命中点，不取消腰射散布。
- **电冲**：修正加密核心的弹匣交接，处理进化形态及换色的重复弹匣、连射后滚筒角度累积。补齐面板、无人机、转面、翼片等随动作的光效。神话形态按击杀触发，不自动换皮；闪电虫、共生关系、死亡注射在 1／3／5 杀时持续进阶。
- **音效**：重排电冲多轨节拍和机械声，平行自动首发和续发改用同组连续素材，重做收尾与声场。连续低弹的提示底层只开一次；不改变射速。
- **背包**：32 件皮肤显示枪身、枪种字母和识别色，5 件配件统一为金边激活样式。保留自定义模型覆盖。

#### 实机复核

在隔离单机中分别测试 11 个 JAR 的完整包和 53 模组组合。已复核四枪的装拆、旧加速器迁移、12 次切换、彩蛋叠加弹效、8 款电冲皮肤的 40 次击杀和 16 次换弹，及四枪 11 组 216 发整匣实射。主音量 20%、玩家音量 100% 时，整匣 −30.8 至 −29.9 LUFS，最高真峰 −17.2 dBTP。对照采用原始动画、效果和声音事件资料与旧版同场景记录，未做原游戏逐帧、逐采样等同比对或远程专服验证。

53 模组组合仍有第三方背包可选兼容、资源路径和地图联网检查报错，旧版也有；11 个 JAR 的完整包测试未出现这些报错。

### 历史版本：[0.1.7](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.7-arsenal-neo121-full) · C.A.R. 切换与检视、弹迹、威胁镜和枪声

- **C.A.R. 切换**：原皮、神话、进化神话各有腰射和开镜切换动作。换口径只切换后续装填偏好，不退出现有弹匣。电槌的干扰器与锤击点通过开火模式键切换。补充检视时眼部与手中遗物的联动特效。
- **弹迹**：普通 C.A.R.、平行使用暖色曳光，电冲、复仇保留能量效果。干扰器用紫色电弧，锤击点用橙金曳光，命中粒子分别处理。以发射时弹种为准，不随命中前切枪而变。
- **数字威胁镜**：开镜时在镜片范围内填色显示可见敌对目标，不再使用全屏描边。移除本模组 64 格上限；仍受实体追踪、渲染距离与遮挡限制。
- **改装与准心**：无可用皮肤的枪不再强加空槽，保留卸下旧件的入口；修正槽位变化后的按钮位置。腰射线条变细，C.A.R. 和电冲十字去掉中心点，不改开镜准心颜色。修复长弹效名称与弹量数字重叠。
- **枪声**：重新混合 C.A.R.、平行和电冲的 91 个声音文件，调整起音、持续层和尾音，不覆盖现有音量设置。

#### 实机复核
隔离实测覆盖 89 项装配与换弹检查、12 条切换动画、普通及特殊检视、两种弹效、72 格敌人及遮挡对照。单实例录音 11 组，216 发两端计数一致。另一次并行冷启动时集成服务器严重卡顿，出现首匣电冲预测与服务端计数不一致。未验证专服多人和全部光影组合。

### 历史版本：[0.1.6](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.6-arsenal-neo121-full) · 开关镜、电冲配件与皮肤、枪声、Axle 改键

- **Axle 身法**：穿戴对应附魔的靴子，二段跳和 Dash 未单独绑定时跟随跳跃键，默认空格。两者都可用时优先二段跳。给 Dash 绑定主键或副键后，普通跳跃不再触发 Dash；清除两处绑定后恢复。
- **开关镜**：四把武器减少起动等待，入镜、退镜分开计时。配件的速度修饰仍生效，不修改普通 TaCZ 武器。
- **电冲装配**：彩蛋改用即用配件槽。旧双槽同时占用时保留彩蛋，原即用配件退回背包，背包满时落地。其他三把枪保留独立彩蛋槽。按改装键（默认 Z），用左上按钮切换激光与枪管的互斥或双装模式。
- **电冲外观**：校正 14 款外观的激光位置，补齐 8 款皮肤的挂载特效，修复击杀进化时排气和眼部网格没有绘制的问题。
- **电冲与平行枪声**：调整 47 段音频的中距、机械、低频和声道混合，保留低弹提示和原音量设置。

#### 实机复核
在隔离的 1.21.1 客户端和集成服务端验证：89 项装配及换弹检查，8 款皮肤 20 次击杀、35 种特效网格，11 组录音、216 发客户端与服务端记录一致。另测 Axle 改键、解绑与原生 TaCZ UMP45 对照。未覆盖专用服务器、多人齐射和所有光影组合。

### 历史版本：[0.1.5](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.5-arsenal-neo121-full) · 切枪、持续射击与特效性能

- **切枪**：通过 TaCZ 自带队列预加载四把原皮枪的模型和动画，预先整理特效网格、骨骼挂点和皮肤阶段表。击杀数仍按实际物品读取。
- **连续开火**：第一人称枪模在兼容的 Sodium 实体顶点格式下按批提交，保留 Mesh Loader 原有的骨骼变换和顶点顺序。未安装 Sodium、开启 Iris 光影、使用包裹过的渲染器或非标准格式时走原通路。没有新增必装前置。
- **特效和界面**：同一网格一次绘制内复用共享顶点的变换，合并相邻 HUD 图元。没有删减模型、粒子、动画、枪声层或弹道。0.1.4 的 912 个枪包文件和 10 个配套 JAR 内容不变。

#### 0.1.5 实机复核

同机隔离测试，53 个运行模组外加测试探针，1280×800、120 FOV、240 FPS 上限、垂直同步关、粒子全部。连续 16 发，9 组武器/皮肤，首圈预热。0.1.4 → 0.1.5 两次冷启动合并：切枪 P95 7.17 → 6.97 ms，连射 P95 8.38 → 8.42 ms，特效组连射 P95 9.19 → 9.16 ms。连射渲染线程平均分配 613 → 441 KiB/帧。帧间隔不是显卡独占耗时，且有局间波动，不代表稳定 240 FPS。

连射 P95 在两轮旧版的波动范围内，没有稳定下降；中位数 5.17 → 4.95 ms，超过 16.67 ms 的帧 41/11522 → 29/11880。进化神话 C.A.R. 仍是最重的组合，不是所有皮肤的 P95 都更低。

每次长测客户端与集成服务端各记录 432 发；另测首拔、双枪、配件、彩弹、声音与换弹。未覆盖专服、多人齐射和所有光影组合。

[0.1.4 完整包与发布说明](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.4-arsenal-neo121-full)

### 历史版本：0.1.4 · 共享枪管与金镜、独立彩蛋槽、首拔与电冲音效

- **冲锋枪与镜具**：电冲补齐枪管挂点。C.A.R. 和电冲可装金色数字威胁、在改装界面选择激光/枪管二选一或双装。双装占满时，先卸一个再切回互斥。C.A.R.、电冲、复仇女神共用白、蓝、紫、金稳定器和腐化枪管。平行不新增枪管槽。本版尚无手枪。
- **彩蛋配件**：四把枪新增独立彩蛋槽，支持和即用配件、皮肤、铁砧并存。旧平行的涂鸦配件从旧槽自动迁移，保留原物品。彩色弹迹和命中不增加伤害；提升腰射精度与操作速度。复仇女神弹匣 +4，一轮四发同色，不额外充能；其他枪 +2。这是本包的扩展规则。
- **首拔**：每把枪第一次切出播放上膛，完成后只做普通拔枪；中途切走下次补播。满弹和空仓都不凭空改变弹数，不代替实际换弹。
- **电冲开火声**：重新混合近场立体声、机件、低频、低弹层和尾声，校准各发起音并保留皮肤音效分支。优化配件槽查询、改装预览和弹迹计算。

在 53 模组的隔离实例中，主音量 20%、玩家 100%、枪声 100%，四把武器 11 组连射为 −30.8 至 −29.8 LUFS，电冲三组均为 −30.3 LUFS。干净完整包主音量 100%、玩家 100%、枪声 200%，整段真峰值 −5.7 dBTP。两轮各 216 发，客户端与集成服务端计数一致，未检出削波。

改装与首拔专项验证了五种枪管、金镜权限、双装保护、旧槽迁移、首拔打断、同型双枪、换皮和实际换弹。单人测试不涵盖专服、公网延迟、多人齐射或所有光影组合。

### 历史版本：[0.1.3 · 电冲与复仇进化皮](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.3-arsenal-neo121-full)

- **电冲冲锋枪（Volt）**：一把枪，原皮另加 13 件可装卸皮肤，包括神话两种形态、三款换色、三款击杀进化皮及五款其他造型。能量弹药，基础 20 发；白、蓝、紫、金、红弹匣分别为 22、24、27、27、32 发。枪上数字、余量条和神话表情屏随状态更新。击杀升级保留动画轨，连续射击使用本系列统一的延迟交接逻辑。
- **复仇女神**：光芒绽放、粉碎核心分别使用自己的配色，按 0 / 1 / 3 / 5 杀显示晶体阶段。换弹时清理残留的四连发动作，防止延迟回调盖住换弹。本系列武器换弹时扣扳机不再提前取消本地动画，仍可切枪打断；按住瞄准时换弹后自动恢复。
- **音效与弹匣**：按游戏实际混音校准四把枪的近场持续射击响度，保留各自的首发、尾音和低弹提示。退出世界时停止复仇满充循环声，避免在断开连接后重启。修复本系列武器的红色弹匣被按紫色容量计算的问题。

在 53 模组的隔离副本中测试：同一主音量 20%、玩家音量 100%、枪声强度 100%，11 组第一人称连射的集成响度为 −30.8 至 −29.7 LUFS。相同场景客户端与集成服务端各计 216 发。另在完整包干净实例测试主音量 100%、枪声强度 200%，整段录音真峰值 −5.7 dBTP。两组均未发现削波；不代表多人同时开火时一定不会过载。复仇两款与电冲三款击杀进化皮各完成五次实击杀，验证 0/1/3/5 阶段。

单机集成服务端回归，未覆盖专用服务器和公网延迟。皮肤表情屏与后座曲线为适配实现，下方旧版本图片和验证数据不作为此版实测。

### 历史版本：[Full r1 与 0.1.2](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.2-arsenal-neo121-full-r1) 验证范围

Full r1 另用干净实例解压验证：11 个运行模组、733 份枪包文件，与本地对应版本逐项校验一致。单人世界测试包含普通、涡轮、进化版复仇女神、平行、C.A.R.、TaCZ UMP 及切枪回调；测试探针不随包分发。

- 修复低帧连射时客户端提前报火、切枪后残留的开火回调。沿用服务端冷却、弹耗、射速和充能公式。
- 复仇女神前部机构按充能进度连续运动，进化皮活动翼片和满充开火动作分开。第一人称保留立体声层次、充能液压声和环境尾音。
- 本包武器修正额外横移倾斜，保留下蹲斜据枪。后座平滑只计水平转动速度。
- 4:3 画面与分倍镜输入不再由武器包接管。HT FOV、HT Optics、HT Input、速度计和 Axle 都已装入 Full r1，但不是武器硬前置。

本地 NeoForge 单机实测：复仇女神 16 组、30/60/90/240 FPS 上限，客户端和集成服务端均记录 512 发，128 次连发请求无冷却拒绝；普通第 24 发、涡轮第 8 发满充。另测纯 ZIP 和完整模组实例；未做公网延迟或专用服务端实测。

### 复仇女神与声音

- 复仇女神使用蓝白能量弹迹与短促枪口闪光。充能光跟随五组磁环和六对磁扣，满充开火单独驱动磁扣动作。移除旧的悬空直线效果。
- Arsenal Acoustics 复用游戏的声音缓存。复仇女神按真实射击回调播放四发节奏，区别冷枪、满充、残弹与环境尾音；切枪时停止持续声。C.A.R. 和平行步枪接入持续开火声处理。
- **TaCZ 设置 → 音效 → 枪声强度**：0–200%，默认 100%。控制开火声，不是总音量。也可退出游戏后修改 `config/arsenal_acoustics-client.toml` 的 `gunfirePercent`。其他枪包自建的声音引擎不在控制范围。
- 枪包使用预处理的 TaCZ Ogg。Acoustics 负责游戏内播放，不是直接读取 Apex 的 .mbnk / .mstr 的解码器。

---

## Forge 1.20.1

以下为旧版 Forge 的安装说明与历史演示，不能用于 NeoForge。


**已有 Minecraft Java 1.20.1 和 Forge 的玩家**：单机或联机客户端再下载 **TaCZ、Arsenal Core、TaCZ Mesh Loader 和本体 ZIP**。独立服务端跳过 Mesh Loader。下面按安装顺序列出测试版本，点击组件名下载。

| 类型 | 组件与下载 | 安装位置 | 还需要什么 / 用途 |
|---|---|---|---|
| 运行环境 | [Minecraft Java 1.20.1](https://www.minecraft.net/en-us/download) | 客户端、服务端 | 在启动器选 Java 版 1.20.1，不是基岩版 |
| 运行环境 | 64 位 Java：[17](https://adoptium.net/temurin/releases/?version=17) / [21](https://adoptium.net/temurin/releases/?version=21) | 启动器或服务端运行环境 | Forge 1.20.1 的 Java 基线为 17，本次实测 21。已有合适运行时无需另装 |
| 必装 | [Forge 47.4.32](https://files.minecraftforge.net/net/minecraftforge/forge/index_1.20.1.html) | 双端，安装到 1.20.1 实例 | 依赖上述游戏与 Java。选 Installer，不放进 `mods/` |
| 必装 | [TaCZ 1.2.0-hotfix2](https://modrinth.com/mod/timeless-and-classics-zero/version/AZ6eoM0j) | 双端 `mods/` | 依赖 Forge；下载 Forge 运行版 JAR，不选 sources |
| 必装 | [Arsenal Core 0.1.0](https://github.com/ht1580/arsenal-core/releases/download/v0.1.0/arsenalcore-0.1.0.jar) | 双端 `mods/` | 依赖 Forge 和 TaCZ。独立前置，ZIP 不含，已有同版只留一份 |
| 模型必装 | [TaCZ Mesh Loader 0.3.0](https://modrinth.com/mod/tacz-mesh-loader/version/qUJpc38c) | 仅客户端 `mods/` | 依赖 Forge 和 TaCZ；用于显示网格枪模，Core 单独运行不需要它 |
| **武器本体** | **[Apex Legends Arsenal · Nemesis RUI ZIP](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-arsenal-nemesis-rui/Apex-Legends-Arsenal-Nemesis-RUI-MC1.20.1.zip)** | 双端解压到实例根目录 | 依赖 Forge、TaCZ、Core；客户端另装上行模型加载器。含主模组 JAR 和 `tacz/htl_arms/` |
| 可选 | [Cloth Config 11.1.165 Forge](https://modrinth.com/mod/cloth-config/version/XDxq18VI) | 客户端 `mods/` | 依赖 Forge；用于 TaCZ 设置页及开镜准心颜色设置 |
| 可选 | [TaCZ Fixes 3.4.2 Forge](https://modrinth.com/mod/tacz-fixes/version/bZq6o5T8) | 选用时双端 `mods/` | 依赖 Forge 47.4.0 或更高版本、TaCZ 和内置的 `tacz_charms`；用于材质、预设等联动 |
| 可选兼容 | [Chamber Clarity 4.0.0](https://modrinth.com/mod/tacz-chamber-clarity/version/vQTc8Vli) | 仅客户端 `mods/` | 依赖 Forge 和 TaCZ；已装时处理 C.A.R. 重复余弹提示 |
| 可选兼容 | [TaCZ Addon 1.2.0-hotfix2](https://modrinth.com/mod/taczaddon/version/11X6EguI) | 选用时双端 `mods/` | 依赖 Forge 和 TaCZ；已装时兼容换弹打断逻辑 |
| 本地可选 | Apex FOV MDH 1.0.0 | 仅客户端，未找到公开下载页 | 依赖 Forge；分倍率灵敏度联动还需 TaCZ，设置页另需 Cloth Config。不影响基础安装 |
| 已内置 | Simple Bedrock Model 2.6.3、MAE 1.1.4、MixinExtras 0.3.6、LuaJ Core/JSE 3.0.8、Commons Math 3.6.1、BCEL 6.6.1 | 随 TaCZ 提供 | 包括嵌套库，不另下载、不解包 |
| 已内置 | `tacz_charms` 1.1.1 | 随 TaCZ Fixes 3.4.2 提供 | 依赖 Forge 和 TaCZ；不要为此重复安装饰品模组 |

双端指联机客户端与服务端；单机按客户端安装一份即可。除了武器 ZIP，模组 JAR 都不要解压。Axle、轮盘和滚轮绑定不属于武器包前置。

[本版说明与校验值](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.0-arsenal-nemesis-rui) · [Arsenal Core 独立主页](https://github.com/ht1580/arsenal-core)

## 安装或升级

1. 退出游戏、停服并备份。将旧 `htltacz-*.jar` 或 `Apex-Legends-Arsenal-*.jar` 移出 `mods/`，将旧 `tacz/htl_arms/` 移到实例外；不要覆盖混装。保留其他枪包和一份正确的 Core。
2. 把上表中的武器 ZIP（不是 GitHub 自动生成的 Source code 压缩包） 解压到**实例根目录**，确认 `mods/Apex-Legends-Arsenal-0.1.0.jar` 和 `tacz/htl_arms/gunpack.meta.json` 都存在。不要把 ZIP 整个放进 mods。双端使用同一版主模组和枪包。
3. 启动后找创造模式的猎标页，检查复仇女神、能量弹药和涡轮增压器。即使 JAR 文件名与旧版相同，也要同时更换 JAR 和枪包。兼容存档的模组 ID 仍为 `htltacz`，版本字段沿用 0.1.0，以标签和校验值区分。

## Nemesis RUI 更新

- **复仇女神**使用能量弹药（每组 60 发）。点按四连发，按住连续点射。普通状态 24 发充满，装上涡轮增压器后 8 发充满。涡轮装在即用配件槽，可与「光芒绽放」或「粉碎核心」皮肤同时使用。
- **枪身弹药屏**覆盖原皮和两款进化皮。上条显示弹匣余量，下条显示充能；剩余不超过 20% 时转橙，空仓显示红色 0。外接瞄具保留枪身屏幕和镜内读数，高倍率下枪身可能在视野外。
- **四连发逐发更新**：枪身、镜框与右下角 HUD 共用读数。显示补偿不修改实际弹量，切枪后不会沿用上一把枪的数字。

隔离客户端与内置服务器的两轮弹药屏检查共记录 63 张截图，覆盖三种外观、六类瞄具、32 发连续射空再换满、显示开关和切枪对照。未验证独立服务器、高延迟联机、最小依赖组合及所有光影和分辨率。

[安装包 SHA-256](SHA256SUMS.txt) · [上版 Kinetic](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.0-arsenal-kinetic)

## 沿用的 Kinetic 功能

- C.A.R. 神话和进化神话皮肤在开镜击杀时收回眼部组件，保留眼球、羽翼和击杀反应。腰射仍显示完整动作。
- 平行和 C.A.R. 高速转向时，开镜准心和枪模按当前帧的后座方向一起移动，不再追上一发弹丸。
- 开镜后新按一次疾跑键可切换可变倍率镜；固定镜不切换。请在按键设置中解绑 TaCZ 原变倍键，避免共键重复触发。切换不同瞄具由 TaCZ Fixes 的“切换瞄准镜”负责，按需绑定到 V。此包不覆盖个人键位。
- 本次 ZIP 仍只含 Arsenal 和枪包。Axle、HTL-Input、Core 与个人配置都不在里面。

## 本版内容

- 平行机瞄区分宽窄照门；C.A.R. 装镜隐藏机瞄计数器。准心配色只改开镜。
- 腰射中心跟随后座，不跟随机散布；换弹保留腰射准心，按住瞄准时在换弹结束后恢复开镜。
- 连射分层、低弹提示和本包武器共用的击杀确认音；皮肤反应音另算，不接管其他 TaCZ 武器。

下方 C.A.R. 截图、视频与音频测量来自历史版本，不是本版复仇女神的验收素材。

### 常见问题

- **看不到复仇女神或枪身弹药屏？** 确认当前实例加载的主模组只有一份，且同时更新 `tacz/htl_arms/`；旧文件名为 `htltacz-*.jar`，不能留在 `mods/`。
- **有枪但模型不显示？** 先检查客户端的 Mesh Loader、枪包路径是否多套了一层目录，再看资源加载错误。
- **没有身法、轮盘或滚轮跳？** 它们不属于武器本体，也不是必装前置。

## 后座与准心

仅 `htl_arms` 中有有效后座表的武器使用专属后座。枪模和准心中心跟随后座，腰射随机散布不带偏中心。下蹲和腾空影响腰射范围，开镜重置累积扩散。平行可安装彩弹或加速器，铁砧接收器独立，强化单发模式。

## 枪口稳定器与激光

打开 TaCZ 改装界面，点击左上角的 **前端** 按钮。模式保存在每一把枪上。

- **二选一** 为默认模式，同一时间只能装备激光器或稳定器。
- **双装** 允许同时安装两件。可按任意顺序安装，切回二选一前需要先取下一件。双装是模组扩展玩法。两件均保留单装位置，外壳允许交叠。
- 白、蓝、紫、金均使用同尺寸方管。水平、垂直后座分别计算。金管沿用紫管减后座效果，关闭枪口闪光和动态光，保留烟雾。
- 使用 TaCZ Fixes 预设时，二选一模式会在拆卸前拒绝冲突的双装组合。TaCZ Fixes 为可选模组。

### C.A.R. 历史画面 · Stability

| 原皮 · 紫色方管与激光 | 进化神话 · 金色方管与激光 |
|---|---|
| ![原皮双装](gallery/front/factory.png) | ![进化神话双装](gallery/front/dual.png) |
| **机瞄读数** | **进化神话 · 1× HCOG 连发** |
| ![机瞄](gallery/front/iron.png) | ![外接瞄具](gallery/front/hcog.png) |

持枪时在枪身查看弹药。机瞄时读数移到照门，外接瞄具接管后改在镜框显示。开镜过渡期间隐藏重复分划。两种神话形态都有击杀反馈，击杀次数不会将普通神话自动变成进化神话。

<details>
<summary>历史验证 · Stability 版（非本次测试）</summary>

[历史实机对照包](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-arsenal-stability/Arsenal-Stability-review.zip) · [历史校验值](SHA256SUMS.txt)

主实例和隔离实例各通过 489 项检查，精简实例通过 115 项。原皮、神话、进化神话各用紫管和金管连发，主实例 60 次开火对应 60 个弹道样本和 60 次 Arsenal 后座。UMP45、MP5A5、UZI 合计 23 次开火，Arsenal 接管 0 次。

在 1600 × 900 的 18 张主实例连发截图中，1× HCOG 红点相对镜框中心的最大水平偏差为 0.5 像素，按镜框两角尖端平均高度和底部横梁估算，最大垂直偏差约 1 像素。测量的是镜内位置，不能据此推断远距离弹着点误差。实机对照包解压后打开 `index.html`，可切换查看 55 张原图及测量记录。

以上测试使用单机内置服务端。完整模组组合出现过 ModernFix 的 BufferBuilder 回收警告，精简实例未复现。采样记录中有 TaCZ Fixes、Xaero 地图和游戏区块渲染的分配调用，尚未确定唯一来源。独立服务器及高延迟联机未验证。

</details>

## C.A.R. 武器与皮肤 · 历史截图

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

## S30 历史测试

[S30 实机视频](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-arsenal-s30/Arsenal-S30-gameplay.mp4) · [动态猎标](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-arsenal-s30/S30-Predator.png)

[254 项单机检查](TESTS-S30.txt)全部通过。视频为隔离实例实录，约 51 秒，1600 × 900、30 fps，音轨振幅降至录音的 2%。[对照包](https://github.com/ht1580/htl-tacz-car/releases/download/v0.1.0-arsenal-s30/Arsenal-S30-review.zip)含 74 张新版截图、1 张修复前对照图及 6 段实机录音。解压后打开 index.html 选择配色、视角或查看音频包络、频段能量及频谱。播放器默认音量 2%。

同一测试世界总音量 20%、玩家音量 100%，取每段开火起音后 680 毫秒测量。

| 项目 | 原皮 | 神话 | 进化神话 | UMP45 | MP5A5 | UZI |
|---|---:|---:|---:|---:|---:|---:|
| 响度（LUFS） | −22.9 | −22.4 | −22.6 | −22.2 | −22.4 | −22.5 |
| 真峰值（dBTP） | −15.0 | −13.2 | −14.1 | −12.4 | −12.2 | −13.9 |

猎标按参考图重绘，由七条 RUI 曲线驱动。枪声为分轨重混，开火保护仅覆盖本模组本地第一人称。多人联机、其他音效叠加和不同设备的输出尚未全面验证。

[Stability 版](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.0-arsenal-stability) · [前端与弹药显示版](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.0-arsenal-front-rui) · [S30 版](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.0-arsenal-s30) · [早期 V3](https://github.com/ht1580/htl-tacz-car/releases/tag/v0.1.0-sight-v3)

非官方玩家作品。相关商标与第三方素材归各自权利人所有。本项目与 EA、Respawn、Mojang、Microsoft 及 TaCZ 团队无隶属关系。
