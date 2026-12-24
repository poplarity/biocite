# 常用湿实验试剂清单 (10 套)

本目录收录 10 套生命科学湿实验常用试剂清单，每套同时提供适合阅读与笔记归档的 Markdown 文件，以及便于脚本和 AI 工具读取的结构化 JSON 文件。每条货号均附带 BioCite 详情直链、文献实测条件与国产替代参考。

如需勾选实验室已有试剂、自定义数量或一键导出采购审批表与 STAR Methods KRT，可直接打开在线交互入口：[https://biocite.org/protocol](https://biocite.org/protocol)。

| 实验清单 | 分类 | 试剂项数 | 参考周期 | 结构化数据 | 在线版本 |
|---|---|---:|---|---|---|
| [磷酸化蛋白 Western Blot 试剂清单（p-AKT Ser473）](./phospho-wb.md) | 蛋白印迹 WB | 14 | 2 天（含一抗过夜） | [JSON](./phospho-wb.json) | [在线交互页](https://biocite.org/protocols/phospho-wb) |
| [常规 Western Blot 试剂清单（含小分子 0.2 μm 膜）](./standard-wb.md) | 蛋白印迹 WB | 14 | 2 天（含一抗过夜） | [JSON](./standard-wb.json) | [在线交互页](https://biocite.org/protocols/standard-wb) |
| [双标免疫荧光 Co-IF 共聚焦试剂清单（EMT: E-Cadherin + Vimentin）](./co-if-confocal.md) | 荧光与病理成像 | 10 | 2 天（含一抗过夜） | [JSON](./co-if-confocal.json) | [在线交互页](https://biocite.org/protocols/co-if-confocal) |
| [石蜡切片免疫组化 IHC（DAB 显色）试剂清单](./ihc-paraffin.md) | 荧光与病理成像 | 10 | 2 天 | [JSON](./ihc-paraffin.json) | [在线交互页](https://biocite.org/protocols/ihc-paraffin) |
| [免疫共沉淀 Co-IP（Protein G 磁珠 + 防重链干扰二抗）试剂清单](./co-ip-pulldown.md) | 蛋白互作 Co-IP | 9 | 2 天 | [JSON](./co-ip-pulldown.json) | [在线交互页](https://biocite.org/protocols/co-ip-pulldown) |
| [CUT&Tag 表观组学建库试剂清单（H3K27ac / H3K4me3）](./cut-tag-epigenetics.md) | 表观与建库 | 9 | 2 天 | [JSON](./cut-tag-epigenetics.json) | [在线交互页](https://biocite.org/protocols/cut-tag-epigenetics) |
| [细胞总 RNA 提取与 RT-qPCR（SYBR Green）试剂清单](./rt-qpcr-sybr.md) | 分子生物学 PCR | 9 | 0.5 天（3-4 h） | [JSON](./rt-qpcr-sybr.json) | [在线交互页](https://biocite.org/protocols/rt-qpcr-sybr) |
| [小鼠脾脏多色流式免疫分型（CD45/CD3/CD4/CD8）试剂清单](./flow-mouse-immune.md) | 流式细胞术 FACS | 10 | 0.5 天（3-4 h） | [JSON](./flow-mouse-immune.json) | [在线交互页](https://biocite.org/protocols/flow-mouse-immune) |
| [肿瘤细胞铁死亡诱导与脂质过氧化检测试剂清单](./ferroptosis-assay.md) | 细胞死亡表型 | 9 | 2 天 | [JSON](./ferroptosis-assay.json) | [在线交互页](https://biocite.org/protocols/ferroptosis-assay) |
| [上皮/肿瘤类器官 3D 基质胶培养试剂清单](./organoid-3d-culture.md) | 3D 类器官培养 | 12 | 7-14 天传代周期 | [JSON](./organoid-3d-culture.json) | [在线交互页](https://biocite.org/protocols/organoid-3d-culture) |

## 在终端浏览或转换为 STAR Methods KRT

```bash
# 列出全部本地清单
python3 tools/biocite_krt.py list-protocols

# 查看单个实验的试剂明细与注意事项
python3 tools/biocite_krt.py list-protocols --slug phospho-wb

# 直接将本地清单导出为 STAR Methods KRT 表格
python3 tools/biocite_krt.py convert protocols/phospho-wb.json --format md
```

欢迎通过 [投稿常用实验试剂清单](../.github/ISSUE_TEMPLATE/protocol-template.yml) Issue 模板补充更多学科的常用实验方案。

所有清单及参考价格区间仅供科学研究使用（RUO），不可用于临床诊断或治疗。
