# 0.1.17 的参照和取舍

## 哪些来自用户的本地版本资料

解包给出 UI 名称、变量、数值和材质信息，不等同于获得了绘制轮廓或所有原始动作曲线。以下配置按名字区分当前武器、空投变体与历史变体；没有把另一个变体的整体参数直接贴过来。

| 武器 | 核对的配置 | RUI 名称或判据 |
|---|---|---|
| 和平捍卫者 | mp_weapon_energy_shotgun.txt | crosshair_shotgun、crosshair_shotgun_hopup。blast_pattern 指向 energy_shotgun_2；projectiles_per_shot=9。 |
| 小帮手 | mp_weapon_wingman.txt | 单持 crosshair_plus；另一个 akimbo_wingman 是双持分支，不用于这版。 |
| 专注 | mp_weapon_esaw.txt | S31 的 crosshair_plus 用于外观参照。弹匣和节奏以用户另给的 S25 开季资料为目标，不把跨赛季数据表标成 S25 原生配置。 |
| 平行步枪 | mp_weapon_vinson.txt | crosshair_alternator。按普通镜口与四款相同小镜口分开，而不是整个枪族统一缩放。 |
| 复仇女神 | mp_weapon_nemesis.txt | crosshair_tri。四连发按弹体与枪声事件分别计。 |
| 电冲、R-99、C.A.R. | mp_weapon_volt_smg.txt / mp_weapon_r97.txt / mp_weapon_car.txt | crosshair_plus。套镜后不叠机瞄，腰射不用开镜设置的颜色。 |

**和平捍卫者**：取带收束的分支作为内置能力，TaCZ 的切换开火模式键控制启停。蓄满 0.90 秒，松开保持 0.35 秒再用 0.75 秒衰减，正常 20 TPS 分别是 18、7、15 游戏刻；动能供弹器按单独速度计算。服务器按 1.00 / 0.85 / 0.65 / 0.45 倍四档发射，界面在档间平滑移动。四个系数与九弹丸数来自配置；具体九点切平面布局是重建，不能称为逐点原始坐标。按住开镜连开两枪时，枪械要先完成拉栓，不能在空膛时提前显示满收束。

**小帮手**：四条腰射线之间留空；机瞄中心环与准点一起投影；使用外接镜不再画机瞄环。低弹加速必须满足增压配件、余弹和备弹条件。**专注**：起转、持续段和暂停后的重置分开处理，三紫与独立涡轮不叠加。没有用减射速、取消 PBR、降分辨率或删皮肤来获得加速。

## 清晰参考片段

这些是外部视频的定位链接，不包含在安装包中。只对照构图、轮廓和顺序；不同视频版本、FOV、色彩后期、码率和准心颜色可能不同，不能把网络压缩后的颜色、亮度或音量当成原始数据。

- 和平腰射四角：[约 00:37](https://www.youtube.com/watch?v=Jvx9v-r9y8E&t=37s)。机瞄前准点与两侧框体：[约 02:16](https://www.youtube.com/watch?v=Jvx9v-r9y8E&t=136s)。
- 和平收束：从[00:33 到 00:34](https://www.youtube.com/watch?v=zMBfW1I-EuY&t=33s)看左、上、右三个标记依次亮起。先看镜框和边缘，再判准点相对位置，不能先把准点强制重叠。
- 小帮手 [约 00:17](https://www.youtube.com/watch?v=gsTgIK0pLqc&t=17s)、[约 00:32](https://www.youtube.com/watch?v=gsTgIK0pLqc&t=32s) 的机瞄中心环；[约 00:44](https://www.youtube.com/watch?v=gsTgIK0pLqc&t=44s) 的四线腰射用于排除额外中心点。
- 同一合集的[小帮手](https://www.youtube.com/watch?v=Uk4JT-DSR4c&t=50s)和[和平](https://www.youtube.com/watch?v=Uk4JT-DSR4c&t=397s)用于交叉核对。按实际可见的 1080p 画面判断，不把标题中的分辨率当作证据。

## 平行进化皮

用用户材料中的变体映射确认是哪套材质，按材质页和着色器槽区分反照率、法线、光泽、镜面与自发光，不按贴图列表顺序猜。四种材料的线性自发光色调：

| 名称 | 线性 RGB | 目标 |
|---|---|---|
| 散热器 | 0 / 2 / 2 | 青色 |
| 重金属 | 1.482 / 0.384 / 0.07 | 橙色 |
| 过热 | 1.482 / 0.384 / 0.07 | 橙色，保留红色涂层及非发光金属差异 |
| 最高段位 | 2.448 / 0.736 / 4 | 紫色 |

色调不是屏幕 sRGB，用它们直接替换整张贴图会把非发光区染色。按底图摘要、阶段和灯区处理，避免侵入玩家自定义贴图；路怒进化另调暖焰。最后同时核对选择的材质、网格实际绑定、GPU 注册与 F2。改变光影会改变映射，按各自光照内的 0 / 1 / 3 / 5 杀比较。

## 代码版本

上游 [Quietmirror Opt13 · 6cddee33](https://github.com/Quietmirror/htl-tacz-car-opt4/tree/6cddee330f91f399c16537e2b649bd2beaa2614c) 已从源码整合，保留 Opt4 至 Opt13 的适用路径与安全回退。上游针对 0.1.16 的脚本不适合在 0.1.17 再执行。关闭优化的同包对照不等于旧版 JAR。
