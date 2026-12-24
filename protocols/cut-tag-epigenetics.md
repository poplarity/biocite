# CUT&Tag 表观组学建库试剂清单（H3K27ac / H3K4me3）

在线交互版（可勾选实验室已有试剂、切换三档方案并导出采购表与 STAR Methods KRT）：[https://biocite.org/protocols/cut-tag-epigenetics](https://biocite.org/protocols/cut-tag-epigenetics)

专为低起始量（10⁴-10⁵ 细胞）染色质图谱设计：涵盖 H3K27ac 与 H3K4me3 常用修饰抗体、无叠氮钠兔 IgG 对照、pAG-Tn5、ConA 磁珠、AMPure XP 与 DNA LoBind 管。

分类：表观与建库 | 难度：高阶实验 | 参考周期：2 天 | 共 9 项试剂与耗材 | 结构化数据：[cut-tag-epigenetics.json](./cut-tag-epigenetics.json)

## 三档方案参考说明

| 方案 | 选型策略 | 参考预算区间 (RMB) |
|---|---|---|
| 原品牌 | 全部保留经典原品牌与货号 | ¥22,900-47,040 |
| 均衡方案 | 核心一抗或关键体系试剂保留原品牌，其余常规内参、二抗、缓冲液、试剂盒与耗材改用国产替代 | ¥14,225-27,790 |
| 国产优先 | 凡表中存在国产替代参考的条目均切换为国产款（若一抗宿主变化需同步核对二抗宿主） | ¥9,785-22,150 |

## 试剂与耗材清单

| 序号 | 角色 | 名称 | 推荐品牌与货号 | RRID / CAS | 文献实测条件与规格 | 国产替代参考 | 均衡方案建议 |
|---:|---|---|---|---|---|---|---|
| 1 | 一抗 | H3K27ac 兔单抗 (活跃增强子标记) | [Cell Signaling Technology #8173](https://biocite.org/reagent/cst-8173) (232 篇引用) | RRID:AB_10949503 | CUT&Tag 1:100；规格 100 μL；文献常见 1:1000 | [ABclonal A7253](https://biocite.org/reagent/abclonal-a7253) (41 篇引用) | 保留原品牌 |
| 2 | 一抗 | H3K4me3 兔多抗 (启动子阳性对照) | [Abcam ab8580](https://biocite.org/reagent/h3k4me3-abcam-ab8580) (1,030 篇引用) | RRID:AB_306649 | CUT&Tag 1:100；规格 100 μL；文献常见 1:1000 | [ABclonal A2357](https://biocite.org/reagent/h3k4me3-abclonal-a2357) (33 篇引用) | 保留原品牌 |
| 3 | 同型对照 | 兔 IgG 同型阴性对照 (无 BSA/无叠氮钠) | [Cell Signaling Technology 49077](https://biocite.org/reagent/ab-v7-cell-signaling-49077-355359) | - | CUT&Tag 阴性本底对照；规格 100 μL | 暂无替换项 | 保留原品牌 |
| 4 | 试剂盒 | CUTANA pAG-Tn5 转座酶建库核心 | [EpiCypher 15-1017](https://biocite.org/reagent/kit-v7-epicypher-15-1017-85d8ed) (60 篇引用) | - | 可选用国产诺唯赞 TD903；规格 24-96 Rxns | [Vazyme TD904](https://biocite.org/reagent/kit-cuttag-vazyme-td904) (153 篇引用) | 可用国产替代 |
| 5 | 试剂盒 | Illumina Multiplex Index 引物盒 | [NEB E7335S](https://biocite.org/reagent/kit-v7-neb-e7335s-0dd865) (206 篇引用) | - | 双端标签文库扩增；规格 24-96 Rxns | [Vazyme TD202](https://biocite.org/reagent/kit-v7-vazyme-td202-37c59d) (164 篇引用) | 可用国产替代 |
| 6 | 常规耗材 | ConA 刀豆球蛋白 A 顺磁珠 | [Bangs Laboratories BP531](https://biocite.org/reagent/cons-v7-bangs-laborato-bp531-a3575f) (130 篇引用) | - | 每反应 10 μL 固定细胞；规格 10 mL | 暂无替换项 | 保留原品牌 |
| 7 | 常规耗材 | AMPure XP DNA 文库纯化磁珠 | [Beckman Coulter A63881](https://biocite.org/reagent/cons-v7-beckman-coulte-a63881-c32d3a) (1,786 篇引用) | - | 1.1× 磁珠纯化去引物二聚体；规格 60 mL | [Vazyme N411](https://biocite.org/reagent/cons-v7-vazyme-n411-6149d1) (381 篇引用) | 可用国产替代 |
| 8 | 常规耗材 | Eppendorf DNA LoBind 1.5 mL 低吸附管 | [Eppendorf 022431021](https://biocite.org/reagent/cons-v7-eppendorf-022431021-403c03) (91 篇引用) | - | 防止纳克级 DNA 挂壁丢失；规格 250 Tubes / Box | 暂无替换项 | 保留原品牌 |
| 9 | 常规耗材 | 无酶双滤芯移液吸头 (200 μL) | [Eppendorf 0030078535](https://biocite.org/reagent/cons-v83-eppendorf-0030078535-013d0b) (510 篇引用) | - | 防气溶胶交叉污染；规格 10 Racks (960 Tips) / Box | [Kirgen KG1213](https://biocite.org/reagent/cons-v83-kirgen-kg1213-b67af5) (240 篇引用) | 可用国产替代 |

## 关键安全与操作注意事项

- CUT&Tag 全程使用活细胞或温和透化核，严禁剧烈涡旋震荡，以免打碎细胞核导致背景明显升高。
- ConA 磁珠与 DNA LoBind 低吸附管对低起始量文库得率影响明显，建议不要随意替换为普通 PP 管。
- PCR 扩增循环数按起始细胞量严格控制（通常 12-15 cycles），避免过扩增产生高重复率。

## 参考操作步骤

1. ConA 磁珠绑定细胞与一抗孵育：活化 ConA 磁珠室温结合 5×10⁴ 活细胞，加入 H3K27ac (1:100)、H3K4me3 (1:100) 或无叠氮兔 IgG 阴性对照 4°C 过夜。
2. 二抗桥接与 pAG-Tn5 转座：孵育抗兔桥接二抗 1 h 后结合 pAG-Tn5 转座体，高盐洗涤后加 Mg²⁺ 37°C 转座切割 1 h。
3. DNA 释放、Index 扩增与磁珠分选：DNA LoBind 管中提取释放片段化 DNA，用 Multiplex Index 引物扩增 13 cycles，AMPure XP 磁珠 1.1× 纯化后送测序。

## 使用边界与声明 (RUO)

本清单及参考价格区间仅供科学研究使用（RUO，Research Use Only），不可用于临床诊断、治疗或体外诊断（IVD）；参考价格区间仅作国内常规科研市场估算，实际报价与货期以品牌官网或授权代理商为准；涉及管控或危化试剂请按所在单位 EHS 与国家规定统一审批申领。
