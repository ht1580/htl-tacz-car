---
name: tacz-arsenal-0117
description: 接手 Apex Legends Arsenal 0.1.17 Opt13 的安装核验、升级、动作与装配验证、回归和性能对照。仅对授权设备工作。
---

# Arsenal 0.1.17 · Opt13

1. 读交付根的 START-HERE.md、PROGRESS.md、QA/REPORT.md，确认[构建清单](references/build.json)和[停止条件](references/verification.md)。旧机证据不能冒充目标设备结果。
2. 确认[本机权限和安装边界](references/client.md)。只读、运行检查、下载、安装、启动、联机、录像、发布分别授权。默认新建隔离实例；不动原有存档和设置，不拷贝账号、令牌或游戏本体。仅用已授权材料。
3. 用[只读检查](scripts/verify.py)验包，不叠加补丁。[三枪表](references/three-guns.md)是玩法说明，[排障](references/diagnostics.md)给出反例。
4. 对照 Apex 的时序、外观、声音，保留 TaCZ 操作和兼容性；不减效果、不降射速、不让准心追随机散布。将物理输入、实机自动操作、离线检查、听感、专服和发布分别记录。
5. 问题先复现并做阴性对照，改最小一层，同哈希复测后更新证据。即使版本同名也核对主 JAR 与枪包。启动成功不代表还原达标。

**0.1.17 已知问题（列入 0.1.18）**：小帮手开火时枪口上扬不明显；和平捍卫者的进化神话皮检视缺少小型护盾电池，弹道不易看见，退镜转腰射后仍会短暂保留收束；专注的枪声仍需调整。 先看 QA/REPORT.md 的玩家实测补充，不把实弹计数当成弹迹可见，不把音频峰值当成听感。
