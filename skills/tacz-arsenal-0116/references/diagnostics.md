# 接续排查 · 已踩过的弯路

[Quietmirror Opt4 源](https://github.com/Quietmirror/htl-tacz-car-opt4/tree/95420b751d0aced4322e713e70c6576663e5fb83) 原目标是 0.1.15。此包为基于 0.1.16 源码的移植，**不用旧增量 ZIP、build.py 或第二个补丁 JAR**。主 JAR 的 `META-INF/arsenal-opt4.txt` 和 [构建指纹](build.json) 区分同名未合并包。替换过的客户端需重新留证，不能拿 0.1.15 测试或旧 0.1.16 结果代替。

## Opt4 逐项定位

只在目标机同意后，给隔离实例单独加下列 JVM 参数之一，重启后复测并移除。不要写系统 JAVA_TOOL_OPTIONS。保留每轮条件和错误。所有开关只作定位，不能用永久关掉效果来宣告通过。

| 故障 | 对照 | 重点 |
|---|---|---|
| 只在本版出现 | `-Dhtltacz.disableOpt4=true` | 关闭优化代码，骨架显示仍声明 mesh，非旧包。 |
| 静态枪皮相互污染 | `-Dhtltacz.uniqueMeshes=true` | 只禁基础数组共享；同顶点数不代表相同模型，变形数据、姿态和缓冲不能共用。 |
| 顶点闪烁、C.A.R. 羽片生硬、开光影法线错 | `-Dhtltacz.stockMesh=true` | 同时禁共享与索引。看 HtlMixinPlugin.preApply → IndexedMesh.begin；单面静态、第一人称、≥256 且不超过 65535 个角点，变形结果、双面与未知布局走原路径。每角 UV、硬边法线、顶点顺序不能变。 |
| 切枪卡或附件晚出现 | `-Dhtltacz.syncPreload=true` | 恢复常规元数据查询，比较首次/热切；不代表关闭所有异步任务。 |
| PBR 丢失或重载后模糊 | `-Dhtltacz.preloadPbr=true` | 强制投机预载 _n/_s，不强制启用光影；验证 Iris 开关、TaCZ Fixes 有无及重载。 |
| 颜色、能量柱、冰晶、LCD 或墙光错 | 总开关，换武器后返回再比 | GunFx 缓存必须单次绘制清空；ArsenalLightPatch 几何、受光面、视角/光位、材质和亮度分别变更。HUD ArsenalType 批次不能跨标签。ClientSkins 合并需隔离各枪阶段副本。 |

## 进一步接手

- 先保留本次错误前后的最小日志片段、原始帧和条件；不要收集整个个人目录、账户或命令行。按时间戳确认日志属于本实例，不拿上次正常退出当作本次成功。改装界面和服务端都要验证物品、目标槽与实例身份，不能仅伪造客户端展示。
- 资源位于游戏目录的 `tacz/htl_arms`。先查 `data/htl_arms/index/guns`、`data/htl_arms/data/guns`、`assets/htl_arms/display/guns`，再查 `htl_skins`、`scripts`、`geo_models`、`animations`、`tacz_sounds`。模型/贴图覆盖要处理旧 lod 与动画引用。不能用高亮盖掉穿插、缺面；用轮廓和固定光位区分 UV、法线、几何与动态阶段问题。
- 有获准的配套源工程时：从 `com.htl.taczaddon` 下的 `arms/TriCadence、Wingman、Devotion、Peacekeeper、SeriesImpact、ArsenalExtras` 入手；保持实发和授权判定在服务端，客户端不按动画帧补发子弹。`skin/SkinSlot.ShotCredit` 在弹丸出膛时记录武器身份、皮肤和挂载序号。`lib/client/SeriesPanel、GunFx、Fx、HotbarTextures` 处理面板、特效、分层声音和预载；枪声前置只在客户端。跟随同一投影，腰射中心不追随机散布。
- 本包供安装、验收和资源定位，并非完整 Java 开发工程；仓库自动生成的 Source code 也不是开发工程。需要修改二进制逻辑且缺少源码时，记录文件、最小复现、数据差异和预期修正，向持有者申请匹配工程，不套旧版构建器、不把缺源码视为缺权限可绕开。
- 不覆盖原包和校验清单。改动必须在已获准的副本；记录变更文件的新旧摘要，并冻结失败样本。历史回归至少同时保留关闭光影、原生 TaCZ、无配件、无击杀和同名武器的对照。
