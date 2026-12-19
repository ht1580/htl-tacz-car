# Arsenal Core 0.1.0

## 扩展一把新武器

1. 在内容模组中定义枪 ID 与允许安装的配件。WeaponSlot 接收存档键、子项键、锁定提示和不兼容提示。Binding 的 fits 负责服务器端验证，equipped 和 detached 只更新该枪的专属状态，物品拆分、归还与满背包掉落由核心处理。
2. 皮肤的插槽键为 HtlSkin，子项键为 Item，PrevDisplay 只在有旧外观时保存。即用配件的键为 HtlHopUp，子项键为空字符串。新武器沿用这两种结构，不复用 CAR 的固定皮肤序号。现有皮肤列表与准入在 SkinSlot，注册新武器时需扩展兼容判断。
3. GunExt.parse 读取武器 display 内 htl 对象。粒子参数由 GunExt.Attached 表达，每个模型的每个挂点持有各自的 ParticleEmitter。调用 update 提交位置、大小、年龄和透明度，坐标为模型像素。模型或资源重载后须丢弃旧发射器。
4. LayeredAudio.play 根据事件、视角、距离、环境与尾声选择音层，Mix.volume 可对某个 ID 调整增益，Mix.started 接收实际语音实例。重载资源调用 LayeredAudio.reset。不要把 CAR 的电槌逻辑、枪声轮换和特殊动画塞进核心。
5. 所有 client 包代码只在客户端接入。核心不注册 CAR 物品，也不引用内容模组。装卸、皮肤切换、声音与粒子须在客户端和服务端同步后分别检查。
