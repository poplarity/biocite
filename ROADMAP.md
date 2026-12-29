# BioCite 公开路线图 (Roadmap)

本文件记录 BioCite ([https://biocite.org](https://biocite.org)) 及本公开配套仓库的阶段进展与后续迭代方向，具体排期会根据科研用户的 Issue 反馈动态调整。

## 当前已上线与就绪基线 (v11.1)

- 资源与文献索引规模：覆盖 8 大品类共 2,322,270 款科研资源、216,713 个靶点与主题、832 个国际与国产品牌、1,388,054 条开放获取文献实证、30,055 张实测验证图及 688,790 篇中文与中英文献。
- 文献共现图谱（`/graph`）：基于 125,574 篇开放获取实验图谱论文，支持共现关系浏览、平行验证对照、多试剂交集反查，以及单篇论文试剂卡（`/paper/<pmcid>`）。
- 方案与投稿前检查（`/protocol`）：在线开放 65 套实验方案与 30 个常见表型验证参考，支持粘贴正文或解析 4 MB 以内的 `.docx` 稿件，核查污染细胞系、补齐缺失 RRID 并导出 STAR Methods KRT。
- 清单核验与实验工具（`/audit`、`/tools`）：提供四模式清单核验（实验检查、采购对比、浏览器本地 0 字节上传的报销翻译、不含混放安全结论的危化核查），以及支持登录后云端同步配方与计算历史的 26 项实验工具。
- 科研社区与界面打磨（`/community`）：上线 28 篇官方整理湿实验精华与结构化实测交流，并完成全站三轮界面排版、暗色对比度与文案体验精修。

## 后续公开迭代方向

### 1. 离线实验清单与表型参考同步（`protocols/` 10 套 -> 30+ 套）

在线站 `/protocol` 已扩充至 65 套开放实验方案与 30 个常见表型验证参考，本仓库 `protocols/` 目录目前保留 10 套离线 Markdown/JSON 清单。后续将按使用频次分批同步更多离线包，优先覆盖：

- 染色质与核酸方向：ChIP-seq / ChIP-qPCR、RIP-qPCR、慢病毒包装与稳转株筛选、CRISPR/Cas9 敲除常规体系。
- 蛋白与免疫分析：双抗夹心 ELISA、细胞核质分离、Phos-tag 磷酸化电泳、石蜡切片多色免疫荧光 (mIHC)。
- 细胞表型与动物实验：Annexin V/PI 凋亡流式、EdU 增殖染色、小鼠组织单细胞解离、冰冻切片 OCT 包埋与染色。

欢迎通过 [投稿常用实验试剂清单](./.github/ISSUE_TEMPLATE/protocol-template.yml) 推荐您课题组常用的实验主题。

### 2. 品牌官网直达链接与停产状态持续校准

在现有品牌公开 Sitemap 直达页核验基础上，继续补充更多国内外品牌的公开在售目录，跟踪货号变更、包装规格与停产替代方案，进一步减少对第三方非商用聚合目录的依赖。

### 3. 投稿检查模板扩展与移动端打印细节

- 围绕 `/protocol` 投稿前 Methods 检查与命令行工具 `tools/biocite_krt.py`，补充更多期刊的资源表导出格式（如 Nature Portfolio Reporting Summary 及常见采购核对列格式）。
- 持续优化手机端在实验台旁查阅稀释比、96 孔板排布与配液公式的显示细节，以及 A4 黑白激光打印清单的版式。

### 4. 同行实测校对与缺失资源补录

结合站内科研社区（`/community`）与本仓库 GitHub Issues，按批次补录缺失试剂、修正反应物种或宿主标注，并补充有文献或说明书依据的溶剂兼容性提醒。

## English Summary

Current v11.1 baseline on BioCite (`https://biocite.org`):

- 2,322,270 research resources across 8 categories, 216,713 targets and topics, 832 brands, 1,388,054 open-access literature evidence records, 30,055 validation figures, and 688,790 Chinese and bilingual papers.
- Literature co-occurrence graph (`/graph`) and `/paper/<pmcid>` resource cards across 125,574 open-access papers, covering co-occurrence links, parallel validation panels, and multi-reagent intersection lookup.
- 65 open protocols, 30 phenotype validation references, and pre-submission Methods check (`/protocol`) with `.docx` parsing (up to 4 MB), cell-line contamination checks, RRID completion, and STAR Methods KRT export.
- Four-mode list audit (`/audit`: experiment check, procurement comparison, local-only zero-byte-upload reimbursement translation, and hazardous-chemical screening without mixed-storage safety endorsement), 26 wet-lab tools (`/tools`) with optional cloud recipe/history sync, and the research community (`/community`) featuring 28 official curated wet-lab guides and three rounds of UI and copy refinement.

Upcoming public milestones for this companion repository and `biocite.org`:

- Sync additional offline Markdown/JSON packages from the 65 online protocols and 30 phenotype references into `protocols/` (expanding from 10 to 30+ bundled checklists, including ChIP-seq, sandwich ELISA, lentiviral packaging, mIHC, and Annexin V/PI apoptosis flow cytometry).
- Expand direct vendor catalog feeds and continuous link/discontinuation verification to further reduce reliance on third-party directory metadata.
- Extend `/protocol` and `tools/biocite_krt.py` export templates for additional journal reporting formats and refine mobile benchtop and A4 printable layouts.
- Incorporate community resource requests, catalog corrections, and verified solvent-compatibility notes via GitHub Issues.
