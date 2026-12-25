# 补充材料生成与校验记录 · round-012 候选 1 中文投稿稿 v1

> 日期：2026-12-25 ｜ 对应稿件：`Manuscript_zh_v1.md` ｜ 目标刊：《中国安全生产科学技术》 ｜ 生成目录：`补充材料/`

## 一、本轮完成内容

按 `Manuscript_zh_v1.md` 补充材料列表，生成补充表S1至S8与补充图S1至S2文件，并附补充图注与补充材料清单。生成脚本 `build_supplementary_zh_v1.py` 只读阶段2 `results_stage2.json`、`injury_industry_panel.csv`、`分析计划.md`、阶段3 `results_v02_addendum.json` 与 `figures/`。校验脚本 `verify_supplementary_zh_v1.py` 独立复核全部数值与文件哈希。

| 编号 | 文件 | 字符 | 字节 | 说明 |
|---|---|---|---|---|
| 补充表S1 | `补充表S1_2024年国家主样本名单与排除情况.md` | 4,140 | 5,793 | 2024年D_GE4与FAT各30国逐国上报总数、未指明计数与份额、有效与主样本判定、阈值列、致死计数门槛与排除原因 |
| 补充表S2 | `补充表S2_2014年国家层面伤害类型构成中位份额与TOTAL分母对照.md` | 1,754 | 2,654 | 2014年12类中位份额与四分位间距，D_GE4与FAT的s12与TOTAL双分母 |
| 补充表S3 | `补充表S3_2024年国家间离散度与FAT国家层Wilson区间汇总.md` | 3,308 | 4,710 | 2024年D_GE4与FAT离散度，FAT国家层Wilson 95%区间中位数汇总 |
| 补充表S4 | `补充表S4_无限定共同面板2014至2024年配对变化.md` | 6,721 | 9,069 | 无限定共同面板s12与TOTAL双分母配对变化，附主趋势样本TOTAL分母对照 |
| 补充表S5 | `补充表S5_敏感性分析汇总.md` | 2,481 | 3,942 | 15项敏感性分析汇总，与英文工作稿表8逐项一致 |
| 补充表S6 | `补充表S6_2024年行业层D_GE4全部12类中位份额.md` | 2,798 | 3,401 | 2024年21个行业D_GE4的12类中位份额与各行业国家数 |
| 补充表S7 | `补充表S7_2024年行业层FAT全部12类中位份额与致死计数.md` | 2,041 | 2,710 | 2024年11个达标行业FAT的12类中位份额、致死计数中位与计数门槛国家数 |
| 补充表S8 | `补充表S8_带日期分析计划_2026-12-25.md` | 6,353 | 12,796 | 阶段2 `分析计划.md` 全文，仅改题头并加英文标题与来源说明，正文逐行一致 |
| 补充图注 | `补充图注.md` | 1,148 | 1,465 | 补充图S1与S2的中英文对照图注 |
| 补充材料清单 | `补充材料清单.md` | 2,294 | 3,863 | 编号、文件、内容与数据来源索引 |
| 补充图S1 | `补充图S1_行业层FAT构成与行业配对差.tif` 与 `.png` | — | 2,129,844 与 272,864 | 原英文稿Figure 5，逐字节拷贝 |
| 补充图S2 | `补充图S2_2014与2024年样本流与报告完整度.tif` 与 `.png` | — | 776,878 与 130,690 | 原英文稿Figure 1，逐字节拷贝 |

## 二、补充表S4的TOTAL分母复算

`results_v02_addendum.json` 已含2024年TOTAL分母主样本构成与配对差，以及主趋势样本TOTAL分母配对变化，但未含无限定共同面板的TOTAL分母配对变化。本轮新建 `results_supp_s4_unrestricted_total.json`（10,220 字节），由生成脚本只读阶段2面板并调用 `analysis.py` 的 `paired_stats` 复算，种子20261225，bootstrap 2,000次。D_GE4为27对，FAT为19对。同一脚本复算的s12结果与阶段2 `change_2014_2024` 全部12类中位数逐项断言一致。无限定共同面板TOTAL分母的关键值：D_GE4 INJ010 +2.40、INJ050 −0.25、INJ120 +0.18个百分点，FAT INJ010 +1.15、INJ050 −1.23、INJ120 +3.61个百分点。主趋势样本TOTAL分母与正文表4注一致：D_GE4 INJ010 +2.94、INJ050 −0.20、INJ120 +0.13，FAT INJ010 +1.15、INJ050 −2.70、INJ120 +5.16。

## 三、校验与门禁结果

- `build_supplementary_zh_v1.py`：113项写入前断言，0违例（`build_supplementary_zh_v1_check.json`）。
- `verify_supplementary_zh_v1.py`：451项断言，0失败（`verify_supplementary_zh_v1.json`），覆盖文件清单、S1逐国60行数值、S2全部12类4个中位与四分位、S3离散度与Wilson、S4双分母逐类与独立复算、S5 15项关键值、S6 21行业×12类、S7 11行业计数与12类、S8正文逐行一致、补充图SHA-256哈希与图注来源、写作纪律。
- 补充图哈希：补充图S1与 `figures/Figure5_sector_FAT_and_paired` 的TIF与PNG逐一一致，补充图S2与 `figures/Figure1_sample_flow` 的TIF与PNG逐一一致，源文件未改动。
- writing_check：补充材料目录全部10个Markdown文件通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无），日志 `writing_check_supp_zh_v1.txt`。
- gate_text：10个Markdown文件均 FAIL 0 / WARN 0，日志 `gate_text_supp_zh_v1.txt`。
- writing-gate：`补充材料清单.md` PASS（AI率 52.2 low，防御性 0，AI 腔 0），`补充图注.md` PASS（AI率 58.9 low，防御性 0，AI 腔 0），日志 `_writing_gate_supp_zh_v1.txt`。
- paper_quality_gate：复跑 PASS，创新性 40/40、学术性 30/30、论文质量 30/30、总分 100/100，日志 `_paper_quality_gate_supp_zh_v1.txt`。

## 四、未改动与下一步

未改动 `Manuscript_zh_v1.md`、英文工作稿 v0.3 及更早版本、表1至表5与英文稿表1至表8及Table 2B、3B、4B数值、阶段1与阶段2原数据与原结果、`figures/` 源文件、文献表、STROBE清单、公开仓库、投稿台账与投稿锁，未推飞书。

下一步：生成STROBE清单中文版，按《中国安全生产科学技术》投稿须知完成双栏A4 8至9页排版（五号字，中文宋体，英文Times New Roman，图表中英文对照），随后门A逐页目检、门C与投稿前复核在投锁并投稿。
