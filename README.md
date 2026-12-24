# BioCite

BioCite ([https://biocite.org](https://biocite.org)) 是面向生命科学湿实验的科研试剂文献引用索引。站点收录了 1,307,302 款试剂与耗材，覆盖 8 大品类（科研抗体、重组蛋白、细胞系与培养工具、实验试剂盒、小分子化合物、常规耗材与缓冲液、模式生物、实验室仪器）、103,592 个靶点与主题和 549 个品牌，并整理了 86,344 条开放获取文献 Methods 原文摘录与 3,505 张公开验证图。搜索排序以开放获取文献里的真实引用记录为依据，不售卖竞价排名。

本仓库是 BioCite 的公开配套仓库，存放可离线查阅和脚本读取的常用实验试剂清单、STAR Methods Key Resources Table (KRT) 整理命令行工具、公开路线图，以及缺失试剂补录与数据勘误的 Issue 反馈通道。

## 在线功能入口

| 功能 | 说明 | 在线地址 |
|---|---|---|
| 试剂与修饰位点检索 | 按靶点、翻译后修饰位点、货号、RRID 或 CAS 检索 8 大品类试剂与文献引用趋势 | [biocite.org](https://biocite.org/) |
| 方案查试剂 | 粘贴实验步骤、输入论文 PMID 或套用 10 套常用模板，整理试剂清单并核对化学与宿主禁忌 | [biocite.org/protocol](https://biocite.org/protocol) |
| 实验工作台 | 跨品牌参数对比、WB 条带间距与 Co-IF 荧光通道冲突检查、批量国产替代评估 | [biocite.org/#compare](https://biocite.org/#compare) |
| 湿实验计算器 | 抗体稀释、摩尔浓度配液（含顺铂禁用 DMSO 提醒）与常用缓冲液换算 | [biocite.org/tools](https://biocite.org/tools) |
| 开源支持与数据说明 | 开放数据来源、许可范围与常见问题说明 | [biocite.org/support](https://biocite.org/support) |

## 10 套常用实验试剂清单

`protocols/` 目录收录了 10 套高频湿实验试剂清单，每套均提供 Markdown 阅读版与结构化 JSON 版，包含品牌货号、文献实测条件、安全操作提示及国产替代参考。

| 实验清单 | 分类 | 项数 | 本地文档 | 结构化数据 | 在线交互页 |
|---|---|---:|---|---|---|
| 磷酸化蛋白 Western Blot (p-AKT Ser473) | 蛋白印迹 WB | 14 | [phospho-wb.md](./protocols/phospho-wb.md) | [JSON](./protocols/phospho-wb.json) | [在线打开](https://biocite.org/protocols/phospho-wb) |
| 常规 Western Blot (含 0.2 μm PVDF 小分子膜) | 蛋白印迹 WB | 14 | [standard-wb.md](./protocols/standard-wb.md) | [JSON](./protocols/standard-wb.json) | [在线打开](https://biocite.org/protocols/standard-wb) |
| 双标免疫荧光 Co-IF 共聚焦 (E-Cadherin + Vimentin) | 荧光与病理成像 | 10 | [co-if-confocal.md](./protocols/co-if-confocal.md) | [JSON](./protocols/co-if-confocal.json) | [在线打开](https://biocite.org/protocols/co-if-confocal) |
| 石蜡切片免疫组化 IHC (DAB 显色) | 荧光与病理成像 | 10 | [ihc-paraffin.md](./protocols/ihc-paraffin.md) | [JSON](./protocols/ihc-paraffin.json) | [在线打开](https://biocite.org/protocols/ihc-paraffin) |
| 免疫共沉淀 Co-IP (Protein G 磁珠 + 抗轻链二抗) | 蛋白互作 Co-IP | 9 | [co-ip-pulldown.md](./protocols/co-ip-pulldown.md) | [JSON](./protocols/co-ip-pulldown.json) | [在线打开](https://biocite.org/protocols/co-ip-pulldown) |
| CUT&Tag 表观组学建库 (H3K27ac / H3K4me3) | 表观与建库 | 9 | [cut-tag-epigenetics.md](./protocols/cut-tag-epigenetics.md) | [JSON](./protocols/cut-tag-epigenetics.json) | [在线打开](https://biocite.org/protocols/cut-tag-epigenetics) |
| 细胞总 RNA 提取与 RT-qPCR (SYBR Green) | 分子生物学 PCR | 9 | [rt-qpcr-sybr.md](./protocols/rt-qpcr-sybr.md) | [JSON](./protocols/rt-qpcr-sybr.json) | [在线打开](https://biocite.org/protocols/rt-qpcr-sybr) |
| 小鼠脾脏多色流式免疫分型 (CD45/CD3/CD4/CD8) | 流式细胞术 FACS | 10 | [flow-mouse-immune.md](./protocols/flow-mouse-immune.md) | [JSON](./protocols/flow-mouse-immune.json) | [在线打开](https://biocite.org/protocols/flow-mouse-immune) |
| 肿瘤细胞铁死亡诱导与脂质过氧化检测 | 细胞死亡表型 | 9 | [ferroptosis-assay.md](./protocols/ferroptosis-assay.md) | [JSON](./protocols/ferroptosis-assay.json) | [在线打开](https://biocite.org/protocols/ferroptosis-assay) |
| 上皮/肿瘤类器官 3D 基质胶培养 | 3D 类器官培养 | 12 | [organoid-3d-culture.md](./protocols/organoid-3d-culture.md) | [JSON](./protocols/organoid-3d-culture.json) | [在线打开](https://biocite.org/protocols/organoid-3d-culture) |

更多索引说明见 [protocols/README.md](./protocols/README.md)。

## 本仓库内容与工具使用

仓库主体包括四部分：

1. 开放实验试剂清单（`protocols/`）：每套清单均链接到对应的 BioCite 试剂详情页，可直接导入 Obsidian 或被生信脚本解析。
2. STAR Methods KRT 命令行工具（`tools/biocite_krt.py`）：仅依赖 Python 3.9+ 标准库，不需安装第三方包。支持把 BioCite 导出的采购审批 CSV、通用中英文试剂 CSV/TSV 或本地清单 JSON 整理为符合 Cell Press / STAR Methods 规范的 Key Resources Table（TSV 或 Markdown），缺少货号的条目保留 `[待核实]`，不做猜测。
3. 公开反馈与补录通道（`.github/ISSUE_TEMPLATE/`）：可在 GitHub Issues 中申请收录缺失试剂或品牌、提交货号与实验条件勘误，或投稿新的湿实验试剂清单。
4. 公开迭代路线图：见 [ROADMAP.md](./ROADMAP.md)。

命令行工具用法示例：

```bash
# 1. 将 BioCite 采购审批 CSV 或通用试剂表转换为 STAR Methods KRT (.tsv 或 .md)
python3 tools/biocite_krt.py convert reagents.csv --format tsv -o krt.tsv
python3 tools/biocite_krt.py convert reagents.csv --format md

# 2. 直接基于仓库内置的实验清单 JSON 生成 KRT（可选 original / balanced / domestic）
python3 tools/biocite_krt.py convert protocols/phospho-wb.json --tier balanced --format md

# 3. 离线浏览全部 10 套实验试剂清单，或查看单项明细
python3 tools/biocite_krt.py list-protocols
python3 tools/biocite_krt.py list-protocols --slug phospho-wb

# 4. 可选联网查询在线模板接口
python3 tools/biocite_krt.py list-protocols --online

# 5. 运行工具单元测试
python3 -m unittest discover -s tests -v
```

## 同系列湿实验离线作图工具

同作者维护的两款离线湿实验作图工具：

- [poplarity/BlotFigure](https://github.com/poplarity/BlotFigure): 离线 Western Blot 条带裁切、分子量标注与多图排版工具。
- [poplarity/GelFigure](https://github.com/poplarity/GelFigure): 离线琼脂糖凝胶电泳图像标注与排版工具。

## 数据来源、开放许可与科研边界 (RUO)

本仓库中的代码、脚本与 `protocols/` 清单采用 MIT License 发布（详见 [LICENSE](./LICENSE)）。BioCite 主站所引用的上游开放科研数据库各自遵循原许可条款：

| 数据来源 | 许可或使用边界 | 用途 |
|---|---|---|
| Europe PMC / NCBI PMC OA | CC BY (2.0/3.0/4.0) / CC0 1.0 | 开放获取文献引用计数、Methods 原文摘录与公开验证图（过滤全部 CC BY-NC / NC-ND 内容） |
| Human Protein Atlas (HPA) | CC BY-SA 3.0 | 蛋白亚细胞定位、组织免疫组化与公开显微验证图 |
| ChEMBL | CC BY-SA 3.0 | 小分子化合物药理活性与作用靶点注释 |
| Expasy Cellosaurus & ICLAC | CC BY 4.0 | 细胞系基础目录与交叉污染或误认警示 |
| YCharOS | CC BY 4.0 | 商业抗体敲除 (KO) 第三方对比验证记录 |
| ENCODE / UniProt / PubChem | ENCODE Open Data / CC BY 4.0 / Public Domain | 表观遗传抗体验证、蛋白理论分子量与位点基准、化合物 CAS 与结构对照 |
| SciCrunch Antibody Registry | 非商用学术目录边界 | 主站部分基础抗体目录与 RRID 元数据源自 SciCrunch，仅限非商用科研检索与原型使用；商业再分发需另行取得授权或改用厂商直连目录。本仓库 `protocols/` 中的 10 套清单均不包含仅来源于 SciCrunch 的条目 |

科研用途与合规边界声明：BioCite 站点数据、本仓库清单与市场参考价格区间均仅供科学研究使用（RUO，Research Use Only），不可用于临床诊断、治疗或体外诊断（IVD）。参考价格区间仅作国内常规科研市场估算，实际报价与货期以品牌官网或授权代理商为准。涉及危化品或管控试剂，请按所在单位 EHS 与国家规定申领。

---

## English Overview

BioCite ([https://biocite.org](https://biocite.org)) is a literature-cited reagent index for wet-lab biology. It indexes 1,307,302 reagents and consumables across 8 categories, 103,592 targets and topics, 549 brands, 86,344 open-access Methods excerpts, and 3,505 open validation figures. Search results are ranked by open-access literature citations rather than paid placement.

Online tools on [biocite.org](https://biocite.org):

- Search reagents, PTM sites, RRIDs, and CAS numbers: [https://biocite.org/](https://biocite.org/)
- Protocol reagent lookup (paste steps, PMID, or start from 10 checklists): [https://biocite.org/protocol](https://biocite.org/protocol)
- Comparison, WB band spacing, Co-IF conflict check, and batch substitution workbench: [https://biocite.org/#compare](https://biocite.org/#compare)
- Wet-lab dilution, molarity (including cisplatin DMSO warnings), and buffer calculators: [https://biocite.org/tools](https://biocite.org/tools)
- Open data sources and documentation: [https://biocite.org/support](https://biocite.org/support)

What is inside this public companion repository:

- `protocols/`: 10 wet-lab reagent checklists in both Markdown and structured JSON, linking each item to its BioCite page along with working conditions, safety notes, and domestic alternatives.
- `tools/biocite_krt.py`: A zero-dependency Python 3.9+ CLI that formats reagent CSV/TSV files (or local protocol JSON files) into Cell Press / STAR Methods Key Resources Tables (`tsv` or `md`), preserving `[待核实]` on missing catalog numbers instead of guessing.
- `.github/ISSUE_TEMPLATE/`: Public issue forms to request missing reagents, report catalog or condition corrections, or contribute new wet-lab checklists.
- `ROADMAP.md`: Public milestone plan.

Related offline wet-lab figure tools by the same author: [poplarity/BlotFigure](https://github.com/poplarity/BlotFigure) (Western blot figures) and [poplarity/GelFigure](https://github.com/poplarity/GelFigure) (agarose gel figures).

License and RUO notice: The CLI code and checklists in this repository are released under the MIT License ([LICENSE](./LICENSE)). Upstream scientific datasets indexed on `biocite.org` remain under their original licenses (Europe PMC CC BY/CC0, HPA CC BY-SA 3.0, ChEMBL CC BY-SA 3.0, Cellosaurus CC BY 4.0, YCharOS CC BY 4.0, ENCODE, UniProt, PubChem, plus SciCrunch Antibody Registry strictly for non-commercial academic metadata). All data is for Research Use Only (RUO) and not for clinical diagnosis.
