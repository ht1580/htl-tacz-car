# 目标设备的权限与客户端安装

**只下载 GitHub Release 的 `Apex-Legends-Arsenal-0.1.16-Opt4-Handoff.zip`。** 不是 GitHub 自动打包的 Source code，也不是 Quietmirror 的旧版增量包。先把外层 ZIP 解压到新的工作目录，保留隐藏目录 `.agents`。不要把外层 ZIP 放进 mods 或游戏目录。不需要从原设备复制登录信息、配置和存档。

## 先询问，默认不安装

建议在目标设备当前聊天中问：

> 我接手的是 0.1.16 Opt4 预发布。可以先只读检查交接包吗？是否允许我在你指定的启动器中新建独立实例“Arsenal 0.1.16 Opt4 QA”，仅向它写入 11 个 JAR、枪包与说明？缺 Java 21、Minecraft 1.21.1 或 NeoForge 21.1.268 时，启动器可能需要联网下载。请确认目标目录、允许的下载及安装范围。默认不改旧实例，不自动启动。

- 只许可阅读：给出计划，不执行脚本。不因为“继续”“导入 Skill”“转给你的”而默认已取得本机安装许可。云端或沙箱拿不到目标机本地确认时只交操作指引。
- 只许可离线：可运行下文只读检查；没有 Python 时先报告，未经同意不安装工具。没有单独准许时不得下载启动器、直接扫描整机、管理员提权、关进程、换 JAR、重绑键位、改音量、解锁安全设置、联网联机或录制。
- 获得安装许可后复述目标实例、绝对路径、写入内容、依赖和回退方法。启动器若复用了已有实例、存在同名目录、路径重定向或需要超出许可的联网/权限，取消并重新确认。不要在旧实例上点击“更新”。只处理新建的独立测试目录。
- **安装完成停下询问**：“允许在刚创建的实例启动游戏、创建一个空白测试世界并按检查表实测吗？”用户自己操作时只提供说明。不要读取账户缓存；登录由本人在正规启动器完成。单机不等于同意连专服、公开截图或上传记录。

## O · 目标机离线核验

在外层工作目录内使用现有 Python 3.11+ 标准库。示例 `python` 在 Windows 也可换成 `py -3.12`，macOS/Linux 可换 `python3`。`-I -B` 隔离本地 Python 路径且不写 pyc。脚本可用绝对路径，从 Skill 目录推导默认文件，不联网。

```text
python -I -B .agents/skills/tacz-arsenal-0116/scripts/verify.py
```

先对照发布页或仓库 SHA256SUMS.txt 校验外层 ZIP（Windows：`Get-FileHash -Algorithm SHA256 -LiteralPath '下载的文件路径'`；macOS/Linux：`shasum -a 256 '下载的文件路径'`）。内层核验包结构、资源、JAR 身份和版本、模型声明、皮肤及 Opt4 标记；运行文件 1,820 个，不含说明。外层 SHA 不能用内层摘要替代。若独立安装 Skill，请将 `--client` 后接内层 mrpack 的完整路径。

## C · 两种路径二选一

**首选：已有支持 .mrpack 的客户端启动器。** 本交接目录内 `client/Arsenal-0.1.16-Opt4-Client.mrpack` 是完整模组载荷，不是下载器。以 [Prism Launcher 导入说明](https://prismlauncher.org/wiki/getting-started/download-modpacks/) 为例，添加实例 → 导入 → 浏览并选择此文件 → 新建独立实例。不要勾自动启动；检查目标使用 Minecraft Java 1.21.1、NeoForge **21.1.268**、64 位 Java **21**。检查启动器解析的实际游戏目录，不以名字猜路径。导入时如提示要合并、替换或版本不可用，先停下。客户端与 Java、游戏本体、NeoForge、账号、光影不捆绑，按需由目标设备授权后从正规来源取得。

经本机授权且已有 Prism 时，助手也可使用[官方命令行](https://prismlauncher.org/wiki/getting-started/command-line-interface/)打开导入界面：`prismlauncher --import "内层 mrpack 的绝对路径"`。应换成本机实际程序和文件路径，由使用者确认新实例。导入时不要带启动参数。导入后核对实例再单独询问；只有另获明确的启动许可后才在启动器选择该实例启动，不猜实例 ID，不传入凭据。

**备选：HTL 等已有启动器。** 由设备使用者同意并协助创建全新隔离的 1.21.1 + NeoForge 21.1.268 配置，指定空白游戏目录。需要时参考 [NeoForge 环境](https://docs.neoforged.net/user/docs/) 和 [客户端安装步骤](https://docs.neoforged.net/user/docs/client/)。不要用 Forge 1.20.1。用已有的压缩工具将内层 mrpack 当 ZIP 打开，**只将 `overrides/` 里的 `mods/`、`tacz/`、`Arsenal-Info/` 三个目录原样复制到新的 gameDir 下**。不要把 overrides 自身套在外层，不要解开 JAR。只要任何目标非空或共享，就先停，不覆盖。不要两条路线重复安装。

导入后先做只读比对，路径换成已确认的实际 gameDir：

```text
python -I -B .agents/skills/tacz-arsenal-0116/scripts/verify.py --instance "新实例的游戏目录"
```

比对不读取存档和账号。纯净基线应只有清单中的 11 个 JAR、1,809 个枪包文件；光影组若已另获许可安装 Iris/Sodium，先记录额外 JAR，使用 `--allow-extra-mods` 才接受无重复 ID 的附加 NeoForge JAR。不要将通过文件检查当作加载成功。某些启动器首次启动才下载安装加载器，已导入但未启动时单独记录。

## 必需与附带

- 主模组 0.1.16 Opt4、Arsenal Core 0.1.1、TaCZ 1.2.0-hotfix2、`tacz/htl_arms` 要配套；客户端另含 Arsenal Acoustics **0.1.4** 和 TaCZ Mesh Loader 0.3.0。不可再叠 0.1.15 主 JAR、旧补丁、Acoustics 0.1.3。
- 随附 Cloth Config 15.0.166（设置页）、HT Input 1.2.0、HT FOV 1.2.0、HT Optics 1.0.0（依赖 TaCZ）、HT Speed 1.0.0、Axle 1.2.0-alpha.29-htl.5（滑铲）。[依赖与来源](https://github.com/ht1580/htl-tacz-car/blob/v0.1.16-arsenal-neo121-full/README.md)。原版 Axle 不共装。
- 专服不导入该客户端包。另经许可的匹配专服只同步主模组、Core、TaCZ 和枪包；测试身法时同版本 Axle 也需两端一致。客户端与专服协议不可混用旧版。
- 首轮无光影，不改用户个人设置。另获同意再测 Iris 1.8.12 + Sodium 0.6.13 + Complementary Reimagined r5.10.1，RP Support 选 LabPBR，`RP_MODE=3`。外层 `optional/` 只放参考预设，不自动启用。旧版推荐组合不是本版实测结论。
- 回退：正常保存退出并确认该测试实例已停，切回原实例即可。不要把测试世界带回旧版。需清理测试实例时先询问并保留必要证据，不能自动删世界或联动删除共享目录。
