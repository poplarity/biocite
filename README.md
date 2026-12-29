# BioCite (v11.1)

BioCite ([https://biocite.org](https://biocite.org)) 是面向生命科学湿实验的科研资源文献引用索引。当前 v11.1 版本收录 2,322,270 款科研资源，覆盖 8 大品类（科研抗体、重组蛋白、细胞系与培养工具、实验试剂盒、小分子化合物、常规耗材与缓冲液、模式生物、实验室仪器）、216,713 个靶点与主题以及 832 个国际与国产品牌，整理了 1,388,054 条开放获取文献实证、30,055 张实测验证图、688,790 篇中文与中英文献和 125,574 篇实验图谱论文。检索结果按开放获取文献中的引用记录排序，不设竞价排名，并经过全站三轮界面与文案体验打磨，方便在实验台旁和电脑端安静查阅。

本仓库是 BioCite 的公开配套仓库，存放可离线查阅和脚本读取的常用实验试剂清单、STAR Methods Key Resources Table (KRT) 命令行转换工具、公开路线图，以及缺失资源补录与数据勘误的 Issue 反馈通道。

## 在线功能入口 (v11.1)

| 功能模块 | 主要内容 | 在线地址 |
|---|---|---|
| 资源与修饰位点检索 | 按靶点、翻译后修饰位点、货号、RRID 或 CAS 检索 2,322,270 款科研资源，查阅稀释比与剂量实测分布及 688,790 篇中英文文献引用记录 | [biocite.org](https://biocite.org/) |
| 文献共现图谱与论文试剂卡 | 基于 125,574 篇开放获取实验图谱论文，提供共现关系、平行验证与多试剂反查，单篇论文试剂卡（`/paper/<pmcid>`）汇总全文实验用品与相近实验参考 | [biocite.org/graph](https://biocite.org/graph) |
| 开放方案与投稿前 Methods 检查 | 收录 65 套开放实验方案与 30 个常见表型验证参考（`/phenotypes/<slug>`）；支持粘贴 Methods 正文或上传 4 MB 以内的 `.docx` 稿件，核查污染或误认细胞系、补齐缺失 RRID 并导出 STAR Methods KRT | [biocite.org/protocol](https://biocite.org/protocol) |
| 四模式清单核验 | 支持粘贴试剂清单或报价表，按实验检查、采购对比、报销翻译（单价、总额与供应商仅在浏览器本地计算，0 字节上传服务器）与危化核查（提示受控项与官方 SDS 入口，不提供化学品混放安全结论）四种视角核对 | [biocite.org/audit](https://biocite.org/audit) |
| 26 项实验工具 | 覆盖配液稀释、PCR 与 96 孔板排布、WB 切膜与 BCA 定量、细胞铺板与污染查验、多色流式配色、动物给药与实验排障；免登录可用，登录后支持云端配方与计算历史同步 | [biocite.org/tools](https://biocite.org/tools) |
| 科研社区 | 内置 28 篇官方整理湿实验精华，支持按实验条件查阅和分享同行实测记录、排障问答与单帖长图 | [biocite.org/community](https://biocite.org/community) |
| 横向对比工作台 | 跨品牌参数对比、WB 条带间距与 Co-IF 荧光通道冲突检查、批量国产替代对照 | [biocite.org/#compare](https://biocite.org/#compare) |
| 开源支持与数据说明 | 开放数据来源、许可范围与常见问题说明 | [biocite.org/support](https://biocite.org/support) |

## 本仓库离线实验清单（10 套精选，在线站已开放 65 套）

在线站 `/protocol` 已提供 65 套开放实验方案与 30 个常见表型验证参考；本仓库 `protocols/` 目录提供其中 10 套高频基础湿实验的离线 Markdown 阅读版与结构化 JSON 版，包含品牌货号、文献实测条件、安全操作提示及国产替代参考。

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

## 本仓库内容与命令行工具

仓库主体包括四部分：

1. 离线实验试剂清单（`protocols/`）：每套清单均链接到对应的 BioCite 资源详情页，可直接导入 Obsidian 或由生信脚本读取。
2. STAR Methods KRT 命令行工具（`tools/biocite_krt.py`）：仅依赖 Python 3.9+ 标准库，无需安装第三方包。支持把 BioCite 导出的采购核对 CSV、通用中英文试剂 CSV/TSV 或本地清单 JSON 整理为符合 Cell Press / STAR Methods 规范的 Key Resources Table（TSV 或 Markdown），缺少货号的条目保留 `[待核实]`，不做猜测。
3. 公开反馈与补录通道（`.github/ISSUE_TEMPLATE/`）：可在 GitHub Issues 中申请收录缺失试剂或品牌、提交货号与实验条件勘误，或投稿新的湿实验试剂清单。
4. 公开迭代路线图：见 [ROADMAP.md](./ROADMAP.md)。

命令行工具用法示例：

```bash
# 1. 将 BioCite 导出的 CSV 或通用试剂表转换为 STAR Methods KRT (.tsv 或 .md)
python3 tools/biocite_krt.py convert reagents.csv --format tsv -o krt.tsv
python3 tools/biocite_krt.py convert reagents.csv --format md

# 2. 直接基于仓库内置的实验清单 JSON 生成 KRT（可选 original / balanced / domestic）
python3 tools/biocite_krt.py convert protocols/phospho-wb.json --tier balanced --format md

# 3. 离线浏览本仓库内置的 10 套实验试剂清单，或查看单项明细
python3 tools/biocite_krt.py list-protocols
python3 tools/biocite_krt.py list-protocols --slug phospho-wb

# 4. 联网查询在线站开放实验方案列表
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
| Europe PMC / NCBI PMC OA | CC BY (2.0/3.0/4.0) / CC0 1.0 | 开放获取文献实证、实验共现图谱、论文试剂卡与公开验证图（剔除全部 CC BY-NC / NC-ND 内容） |
| Human Protein Atlas (HPA) | CC BY-SA 3.0 | 蛋白亚细胞定位、组织免疫组化与公开显微验证图 |
| ChEMBL | CC BY-SA 3.0 | 小分子化合物药理活性与作用靶点注释 |
| Expasy Cellosaurus & ICLAC | CC BY 4.0 | 细胞系基础目录与交叉污染或误认警示 |
| YCharOS | CC BY 4.0 | 商业抗体敲除 (KO) 第三方对比验证记录 |
| ENCODE / UniProt / PubChem | ENCODE Open Data / CC BY 4.0 / Public Domain | 表观遗传抗体验证、蛋白理论分子量与位点基准、化合物 CAS 与结构对照 |
| SciCrunch Antibody Registry | 非商用学术目录边界 | 主站部分基础抗体目录与 RRID 元数据源自 SciCrunch，仅限非商用科研检索与原型使用；商业再分发需另行取得授权或改用厂商直连目录。本仓库 `protocols/` 中的清单均不包含仅来源于 SciCrunch 的条目 |

科研用途与合规边界声明：BioCite 站点数据、本仓库清单与市场参考价区间均仅供基础科学研究使用（RUO，Research Use Only），不可用于临床诊断、治疗或体外诊断（IVD）。参考价区间仅作国内常规科研市场估算，在售状态、实际报价与货期以品牌官网或授权代理商为准。涉及危化品或管控试剂，请按所在单位安保与国家规定核验官方 SDS 并依规申领，站点不提供化学品混放安全结论。

---

## English Overview

BioCite ([https://biocite.org](https://biocite.org), v11.1) is a literature-cited scientific resource index for wet-lab biology. It indexes 2,322,270 research resources across 8 categories (antibodies, recombinant proteins, cell lines and culture tools, assay kits, biochemicals, consumables and buffers, model organisms, and laboratory instruments), covering 216,713 targets and topics, 832 international and domestic brands, 1,388,054 open-access literature evidence records, 30,055 open validation figures, 688,790 Chinese and bilingual papers, and 125,574 experiment-graph papers. Search ranking is driven by open-access literature citations rather than paid placement, with three rounds of interface and copy refinement for clear benchtop reading.

Online modules on [biocite.org](https://biocite.org):

- Resource & PTM search (targets, PTM sites, catalog numbers, RRIDs, CAS numbers, and dilution/dose distributions): [https://biocite.org/](https://biocite.org/)
- Literature co-occurrence graph (co-occurrence links, parallel validation markers, multi-reagent paper intersection, and `/paper/<pmcid>` reproducible paper resource cards across 125,574 papers): [https://biocite.org/graph](https://biocite.org/graph)
- Open protocols & pre-submission Methods check (65 open protocols, 30 phenotype validation references, `.docx` parsing up to 4 MB, cell-line contamination checks, RRID completion, and STAR Methods KRT export): [https://biocite.org/protocol](https://biocite.org/protocol)
- Four-mode list audit (experiment check, procurement comparison, local-only zero-byte-upload reimbursement translation, and hazardous-chemical screening with official SDS links and no mixed-storage safety endorsement): [https://biocite.org/audit](https://biocite.org/audit)
- 26 wet-lab tools (molarity, dilution, PCR & 96-well plate layout, WB & BCA equalization, cell plating & Cellosaurus check, multicolor flow panel check, animal dosing, and troubleshooting, with optional cloud recipe and history sync after sign-in): [https://biocite.org/tools](https://biocite.org/tools)
- Research community (peer wet-lab notes, Q&A, and 28 official curated wet-lab guides): [https://biocite.org/community](https://biocite.org/community)
- Comparison workbench & open data documentation: [https://biocite.org/#compare](https://biocite.org/#compare) · [https://biocite.org/support](https://biocite.org/support)

What is inside this public companion repository:

- `protocols/`: 10 bundled offline wet-lab reagent checklists in Markdown and structured JSON (out of 65 open protocols available online), linking each item to its BioCite page with working conditions, safety notes, and domestic alternatives.
- `tools/biocite_krt.py`: A zero-dependency Python 3.9+ CLI that formats reagent CSV/TSV files (or local protocol JSON files) into Cell Press / STAR Methods Key Resources Tables (`tsv` or `md`), preserving `[待核实]` on missing catalog numbers instead of guessing.
- `.github/ISSUE_TEMPLATE/`: Public issue forms to request missing resources, report catalog or condition corrections, or contribute new wet-lab checklists.
- `ROADMAP.md`: Public milestone plan.

Related offline wet-lab figure tools by the same author: [poplarity/BlotFigure](https://github.com/poplarity/BlotFigure) (Western blot figures) and [poplarity/GelFigure](https://github.com/poplarity/GelFigure) (agarose gel electrophoresis figures).

License and RUO notice: The CLI code and checklists in this repository are released under the MIT License ([LICENSE](./LICENSE)). Upstream scientific datasets indexed on `biocite.org` remain under their original licenses (Europe PMC CC BY/CC0, HPA CC BY-SA 3.0, ChEMBL CC BY-SA 3.0, Cellosaurus CC BY 4.0, YCharOS CC BY 4.0, ENCODE, UniProt, PubChem, plus SciCrunch Antibody Registry strictly for non-commercial academic metadata). All data and reference price ranges are strictly for Research Use Only (RUO) and not for clinical diagnosis.
