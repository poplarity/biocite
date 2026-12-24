# BioCite 公开路线图 (Roadmap)

本文件记录 BioCite ([https://biocite.org](https://biocite.org)) 及本公开仓库近期的迭代方向，具体排期会根据科研用户的 Issue 反馈动态调整。

## 1. 常用实验试剂清单扩充 (10 套 -> 30+ 套)

当前已开放 10 套常见湿实验清单（详见 [protocols/](./protocols/)）。后续计划按实验频次逐步补齐至 30 套以上，优先覆盖以下方向：

- 染色质与核酸方向：ChIP-seq / ChIP-qPCR、RIP-qPCR、慢病毒包装与稳转株筛选、CRISPR/Cas9 敲除常规体系。
- 蛋白与免疫分析：双抗夹心 ELISA、细胞核质分离、Phos-tag 磷酸化电泳、石蜡切片多色免疫荧光 (mIHC)。
- 细胞表型与动物实验：Annexin V/PI 凋亡流式、EdU 增殖染色、小鼠组织单细胞解离、冰冻切片 OCT 包埋与染色。

欢迎通过 [投稿常用实验试剂清单](./.github/ISSUE_TEMPLATE/protocol-template.yml) 直接推荐您常用的实验主题。

## 2. 品牌官网直连目录与货号更新

持续扩展更多国内外品牌公开在售目录，提升货号、包装规格、停产状态和官网直达链接的覆盖面，逐步减少对第三方聚合目录的依赖。

## 3. 移动端浏览与实验室打印体验

继续打磨手机端在实验台旁查阅稀释比、分子量与缓冲液配方的阅读体验，以及 A4 黑白激光打印核对表和表格导出的排版细节。

## 4. 开源工具与社区校对

- 扩展 `tools/biocite_krt.py`，支持更多期刊投稿模板（如 Nature Portfolio Reporting Summary 与常见国产采购审批单列格式）。
- 依据 GitHub Issues 持续补录缺失试剂、修正物种/宿主标注，并补充实测验证过的溶剂兼容性提醒。

## English Summary

Planned public milestones for BioCite (`https://biocite.org`) and this companion repository:

- Expand `protocols/` from 10 to 30+ wet-lab reagent checklists (ChIP-seq, ELISA, lentiviral packaging, Annexin V/PI apoptosis flow cytometry, mIHC, and tissue dissociation).
- Broaden direct brand catalog feeds (including domestic and international suppliers) to improve catalog freshness, pack-size accuracy, and discontinued-item tracking.
- Refine mobile benchtop reading layouts and printable A4 black-and-white lab checklists.
- Extend `tools/biocite_krt.py` for additional journal resource table formats and incorporate community reagent requests and data corrections via GitHub Issues.
