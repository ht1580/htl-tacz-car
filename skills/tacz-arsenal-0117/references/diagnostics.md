# 接续排查 · 已踩过的弯路

[Quietmirror Opt13 源](https://github.com/Quietmirror/htl-tacz-car-opt4/tree/6cddee330f91f399c16537e2b649bd2beaa2614c)。本版按对应提交整合；不再叠加旧 JAR、增量补丁或安装脚本。主 JAR 内核对 META-INF/arsenal-opt13.txt、htltacz.mixins.json，外置枪包另核哈希。

## Opt13 逐项定位

只在目标机同意后，给隔离实例单独加下列 JVM 参数之一，重启后复测并移除。不要写系统 JAVA_TOOL_OPTIONS。保留每轮条件和错误。所有开关只作定位，不能用永久关掉效果来宣告通过。

| 故障 | 对照 | 重点 |
|---|---|---|
| 静态烘焙复用 | -Dhtltacz.disableBakeReuse=true | 关复用，检查重载与跨形态错网格。 |
| 模型直出 | -Dhtltacz.disableOpt13=true | 保留和平横向拉栓修正，重跑同镜头。 |
| 和平转枪 | -Dhtltacz.disableOpt11=true | 隔离对照，同时回退后续优化。 |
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
- 公开包不含主模组的私人源码、原始解包和开发脚本。需要定位时保留匿名化最小复现、运行摘要及本版枪包。
- 不覆盖原包和校验清单。改动必须在已获准的副本；记录变更文件的新旧摘要，并冻结失败样本。历史回归至少同时保留关闭光影、原生 TaCZ、无配件、无击杀和同名武器的对照。
## 本轮反例
- 先用隔离调用链确认是哪里触发再次烘焙。这里 TaCZ 的 getStateMachineParam、getModelTexture 和 ShellRender 调用的 getShellModel / getShellTextureLocation 都会强制拉起一套模型。只优化 Lua 会把卡顿挪到弹壳；模型、弹壳和预热要走同一条路径。仅当平行的阶段链至此只有 texture 和 htl 变化才共享父参数，并直接读这档的底图；遇到 Lua 参数、骨骼、动画等差异保留原路径。用 R99 的真实三档参数作阴性对照，不能把所有阶段一刀切到父参数。
- Iris 的 SimplePBRLoader 会自行构造 _n/_s 纹理，提前注册到 Minecraft 的纹理管理器不会消掉击杀升级当帧的第二次解码。只把当前平行进化外观的下一对 CPU 像素放在内存，按资源实例和完整 ID 交接一次。加载/关闭/再次加载、换枪、退出清理，未就绪走标准路径，不能在后台线程触碰 GL。实测时分无光影、Iris 与无 Iris，记录同一升级窗口的最长帧和最终色相，不把载入成功当作性能改善。
- mesh-loader 0.3.0 的 cachedTexture 绑定模型；升级共享父骨架却不能一直用初始底图。只看击杀数和火花会漏错色。先看最终模型、再看 GPU 注册和 F2，零杀新枪必须复原。只提前解码当前枪下一阶段，不重建动画机或清全局缓存。
- 内置收束不是物品。保留旧线号和取回分支，不发新物品、不设槽、不删除旧世界命名件。集成服同网络 ID 的两端不是同一对象，分开计时。看实射向量验证弹群，UI 可插值而伤害不可插值。
- 卡顿时对照发射时间与到包时间，不要改射速掩盖差异。按目标及时窗排查重复音，留晚到确认和原生 TaCZ 阴性组。镜内多黑线先逐枪换空白墙或换方位，排除旧弹孔；不能为截图删渲染器或改玩家粒子。
- 公用 Lua 从 codegen/states 生成，8 份脚本以原字节为准；不要将构建片段一并放进枪包。正式模组不带 QA 探针、启动参数和测试世界。
