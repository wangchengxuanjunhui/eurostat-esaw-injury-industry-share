# 数字对账与来源追踪 · 阶段3-Eurostat伤害类型行业 Manuscript_draft_v0.1

> 日期：2026-12-25 ｜ 稿件：Manuscript_draft_v0.1.md（82,982 字符，586 行，8 表，5 图注，20 条文献）
> 主数据与结果：`阶段2-Eurostat伤害类型行业/results_stage2.json`（666 KB。34 项断言 0 失败）与 `injury_industry_panel.csv`（1,364 行 × 61 列）｜ 数值回查脚本：`阶段3-Eurostat伤害类型行业/check_numbers_v01.py`（0 失败）

## 一、口径与舍入规则

- 所有份额由 `results_stage2.json` 中的比例值（0 至 1）乘 100 后保留 2 位小数。百分数差（percentage points, pp）同样乘 100 后保留 2 位小数并带符号。负号用 ASCII "-"，数值区间用 "–"。
- p 值保留 4 位小数，低于 0.0001 记为 "<0.0001"。BH q 值国别层用 JSON 字段 `q_wilcoxon_bh`（12 类族内，由 Wilcoxon p 计算），行业层用 JSON 字段 `q_industry_bh`（11 行业族内，按 INJ010 与 INJ120 两族分别计算）。
- 置信区间为按国家整群 bootstrap 的 95% 百分位区间（B=2000，seed=20261225）。置换检验 20,000 次（seed=20261225 与 seed+1，中位数与均值两种统计量）。符号检验双侧。
- 主分母：12 类已指明伤害合计 `s12`。主样本：`valid` 且 UNK/TOTAL ≤ 0.20（4 位小数比较）。替代分母 `s13`（12 类加 OTH）与 `TOTAL` 只作敏感性。
- 2024 年英国无行。2014 年主样本含英国。2014 年 b 旗标五国 BE、EL、FR、NL、NO 在全部单元格带 b。2024 年无旗标。

## 二、表 1 来源（样本流与报告完整度）

| 表 1 面板 | 稿件数字 | JSON 路径 |
|---|---|---|
| Panel A 2014 D_GE4 | has 31 / valid 31 / main 28 / 10% 27 / 5% 25 | `sample_flow.by_year_sev["2014_D_GE4"].has_total/.valid/.main/.thr10/.thr5` |
| Panel A 2014 FAT | 31 / 31 / 25 / 18 / 16 / FAT≥20 21 / FAT≥10 22 | `sample_flow.by_year_sev["2014_FAT"]` 同名字段 |
| Panel A 2024 D_GE4 | 30 / 30 / 28 / 26 / 25 | `sample_flow.by_year_sev["2024_D_GE4"]` |
| Panel A 2024 FAT | 30 / 28 / 20 / 19 / 14 / FAT≥20 15 / FAT≥10 17 | `sample_flow.by_year_sev["2024_FAT"]` |
| Panel B 国家集合 | 各年主样本国家名单与排除名单。IE 29 起全 UNK、LU 4 起全 OTH | `by_year_sev[].main_countries/.excluded_from_valid/.invalid_with_data`。`unk` 分支 |
| Panel C UNK 中位/四分位/最大 | 2014 D_GE4 1.21%（0.20–3.14，最大 95.20% CH，>10% 4，>20% 3） | `by_year_sev["2014_D_GE4"].unk` 的 `median/q1/q3/max/max_geo/n_gt10/n_gt20` |
| Panel C 2014 FAT | 4.56%（0.00–17.80，最大 57.05% FR，13，6） | `by_year_sev["2014_FAT"].unk` |
| Panel C 2024 D_GE4 | 1.13%（0.12–3.06，最大 95.21% CH，4，2） | `by_year_sev["2024_D_GE4"].unk` |
| Panel C 2024 FAT | 4.03%（0.00–25.00，最大 74.10% FR，9，8） | `by_year_sev["2024_FAT"].unk` |
| 网格与 TOTAL 行 | 1,364 行。62 条 TOTAL 行。UK 2024 缺 22 个行业行 | `sample_flow.grid_rows/.total_rows/.has_data_by_year/.uk_2024_no_data_rows` |

## 三、表 2 来源（国家层面 12 类伤害构成）

- 四组面板全部取自 `composition_2024` 与 `composition_2014` 的 `D_GE4` 与 `FAT` 对象，每个类别 `INJ010` 至 `INJ120` 的 `n/median/q1/q3/ci95/min/min_geo/max/max_geo` 逐项对应。排序采用 `ORDER_GE4` / `ORDER_FAT` 固定次序。
- 正文 3.2 节引用的数值：2024 D_GE4 INJ010 41.81%（Q1 31.20，Q3 46.73，CI 34.29–45.48，NL 11.23，MT 62.68）、INJ030 25.40%（19.91–35.00，CI 21.02–34.42，RO 11.10，IE 47.73）、INJ020 18.16%（12.70–24.08，CI 14.18–22.62，MT 3.15，BG 40.57）、INJ050 2.87%、INJ060 2.13%、INJ120 1.49%。2024 FAT INJ120 45.13%（19.12–57.14，CI 26.59–55.30，DE 0.00，CY 100.00）、INJ050 24.68%（20.00–29.68，CI 20.34–29.12，CY 0.00，MT 75.00）、INJ020 6.45%、INJ080 4.90%、INJ010 3.34%（最高 IS 40.00%）、INJ110 2.24%、INJ060 0.73%。2014 D_GE4 INJ010 41.26%（CI 29.40–43.07）、INJ030 25.44%、INJ020 17.58%、INJ050 4.90%、INJ060 2.58%、INJ120 0.85%。2014 FAT INJ120 38.46%（22.22–47.83，CI 23.37–43.91）、INJ050 30.08%（15.79–39.62，CI 16.07–38.46）、INJ080 7.14%、INJ020 6.25%、INJ060 2.63%、INJ010 2.62%。
- 对照来源：上述所有数字均可在 `composition_2024`/`composition_2014` 的对应键回查，`check_numbers_v01.py` 逐行核对 48 行表格。

## 四、表 3 来源（同国同年 FAT 减 D_GE4 配对差）

- 全部取自 `paired_fat_minus_ge4["2024"]` 与 `paired_fat_minus_ge4["2014"]` 的 12 个类别对象：`n/median/q1/q3/n_pos/n_neg/n_zero/min/min_geo/max/max_geo/ci95/wilcoxon.p_two_sided/permutation_median.p_two_sided/sign_test.p_two_sided/q_wilcoxon_bh`。
- 正文 3.3 节引用的数值：2024 P1 INJ120 +44.75（Q1 18.67，Q3 54.46，CI 24.89–52.71，17/1/2，MT −0.20，CY +98.25，Wilcoxon p=0.0002，q=0.0006，置换中位 p=0.0013，符号检验 p=0.0001）。P2 INJ050 +19.96（12.00–25.79，CI 15.84–25.78，18/2/0，SE −6.72，MT +74.87，p=0.0002）。P3 INJ010 −38.73（−44.94 至 −25.27，CI −44.20 至 −26.62，1/19/0，MT −62.68，IS +17.93，p=0.0001）。INJ030 −20.88（CI −27.67 至 −18.32，1/19，q=0.0006）。INJ020 −16.37（CI −20.95 至 −6.84，3/17，q=0.0034）。INJ080 +4.86（CI 0.00–6.24，13/3/4，q=0.0031）。INJ110 +1.94（CI −0.13 至 3.43，p=0.0429，q=0.0644）。
- 2014 S1：INJ120 +38.34（21.16–47.48，CI 21.38–42.20，21/1/3）、INJ050 +24.70（13.15–32.52，CI 14.07–32.25，23/2/0）、INJ010 −38.05（−42.88 至 −24.97，CI −41.84 至 −26.35，1/24/0）、INJ030 −22.01、INJ020 −11.09、INJ080 +7.14，均来自 `paired_fat_minus_ge4["2014"]`。
- FAT 计数门槛子集：`paired_threshold_subsets["2024_ge20"]`、`["2024_ge10"]`、`["2014_ge20"]`、`["2014_ge10"]` 的 `INJ120/INJ050/INJ010` 中位数与 n。正文数值 +46.44/+19.19/−33.28（2024 n=15）、+46.44/+20.72/−38.12（2024 n=17）、+38.34/+28.28/−34.86（2014 n=21）、+39.74/+26.49/−36.45（2014 n=22）。

## 五、表 4 来源（2014 至 2024 同国配对变化）

- 全部取自 `change_2014_2024["D_GE4"]` 与 `change_2014_2024["FAT"]` 的 12 个类别对象：`n/median/q1/q3/n_up/n_down/n_zero/ci95/wilcoxon.p_two_sided/permutation_median.p_two_sided/sign_test.p_two_sided/q_wilcoxon_bh`。
- 正文 3.4 节数值：D_GE4 n=27，INJ010 +2.06（−1.58 至 4.29，17/10/0，CI −1.03 至 3.41，p=0.1184，q=0.2950）、INJ120 +0.22（−0.14 至 0.47，16/8/3，CI 0.00–0.42，p=0.1229）、INJ050 −0.66（−1.60 至 0.21，8/19/0，CI −1.07 至 −0.02，p=0.1075）、INJ030 −0.60（p=0.7186）、INJ020 +0.01（q=0.6013）、INJ060 −0.20（p=0.0068，q=0.0816）、INJ040 −0.11（p=0.0225，q=0.1350）。
- FAT n=19，INJ120 +5.97（0.00 至 15.12，12/4/3，p=0.0340，q=0.2040）、INJ010 +1.17（0.00 至 3.10，14/3/2，CI 0.03–3.10，p=0.0552，q=0.2208）、INJ050 −3.18（−9.94 至 3.38，8/11/0，CI −8.59 至 3.38，p=0.2684，q=0.5326）、INJ080 −1.11（p=0.0200，q=0.2040）。

## 六、表 5 来源（2024 行业层 D_GE4 构成与首位）

- 表 5A 与图 4A 取自 `industry_D_GE4["2024"][sector]`（21 个行业 A 至 U）的 `n` 与 `cats[cat].median`。表 5B 取自同一对象的 `top1/top1_median/top2/top2_median/top_gap/tie_top_two`。
- 正文 3.5 节数值：n=13 至 28。INJ010 领先 16 个行业、INJ030 领先 5 个（R 39.52%、O 37.42%、T 36.63%、Q 34.03%、P 31.83%）。INJ010 最高 C 46.45%、G 45.62%、I 43.84%、U 42.39%、N 38.75%、E 38.41%、F 38.06%。并列 6 个行业 D（4.76）、H（2.67）、J（2.25）、K（4.30）、Q（4.31）、S（0.45）。INJ060 最高 I 10.99% 与 D 4.04%。INJ050 最高 P 4.07%、Q 3.85%、S 3.74%、H 3.62%、A 3.10%、R 2.90%。
- 全有效样本首位与并列敏感性：`sensitivity.leading_type_allvalid_sensitivity.D_GE4`（首位变化 H、J、S。全有效并列 D、H、J、K、P、S）。
- 2014 行业层数值：`industry_D_GE4["2014"]`（INJ010 领先 14 个、INJ030 领先 7 个：J、K、O、P、Q、R、U。并列 D 4.95、H 0.32、K 3.22。首位变化 J、K、T、U）。

## 七、表 6 来源（2024 行业层 FAT 构成与配对差）

- 表 6A 取自 `industry_FAT["2024"][sector]`（11 个达标行业）的 `n/count_median/lt10/lt20/cats[cat].median`。表 6B 取自 `industry_paired_fat_minus_ge4_2024[sector]` 的 `INJ010` 与 `INJ120` 对象（`n/median/ci95/n_pos/n_neg/wilcoxon.p_two_sided/q_industry_bh`）。
- 正文 3.6 节数值：11 个行业 A、B、C、E、F、G、H、I、M、N、O，n=17/10/20/12/18/13/19/13/11/16/15。中位计数 F 13.5、H 9.0、C 7.0、A/E/G 4.0、N 3.5、O 2.0、B/I/M 1.0。少于 10 起国家数 8/18（F）至 13/13（I）。INJ120 领先 7 个行业 H 58.33%、F 46.43%、G 42.86%、E 35.42%、C 33.33%、N 25.00%、B 16.67%。A 与 I 由 INJ050 领先 30.00% 与 50.00%。C 烧烫伤 27.78%、E 25.00%。M 与 O 各类中位 0。
- P4 INJ010 11 个行业中位：A −33.57（q=0.0210）、B −30.98（q=0.0745）、C −41.29（q=0.0006）、E −31.31（q=0.0065）、F −36.42（q=0.0007）、G −34.84（q=0.0044）、H −30.49（q=0.0006）、I −43.00（q=0.0183）、M −38.05（q=0.0052）、N −31.73（q=0.0029）、O −23.21（q=0.0029）。
- P5 INJ120：H +57.45（q=0.0037）、F +45.64（q=0.0037）、G +42.59（q=0.0121）、E +34.14（q=0.0206）、C +33.17（q=0.0037）、N +22.19（q=0.0206）、A +18.71（q=0.0167）、B +16.05（q=0.0770）、I 0.00、M −0.34、O 0.00。

## 八、表 7 来源（国家间离散度与 Wilson 区间）

- 表 7A、7B 取自 `dispersion["2024_D_GE4"]` 与 `dispersion["2024_FAT"]` 的 `n/median/q1/q3/iqr_pp/min/min_geo/max/max_geo/range_pp`。表 7C 取自 `wilson_2024_fat_summary[cat]` 的 `lo_median/hi_median/n`。
- 正文 3.7 节数值：2024 D_GE4 INJ010 IQR 15.53、极差 51.46（NL 11.23–MT 62.68）。INJ030 IQR 15.09、极差 36.64（RO 11.10–IE 47.73）。INJ050 0.13%（MT）至 38.42%（DE）。INJ110 0.00%（CY）至 34.38%（NL）。2024 FAT INJ120 IQR 38.03、极差 100.00（DE 0.00–CY 100.00）。INJ050 IQR 9.68、0.00%（CY）至 75.00%（MT）。Wilson 中位区间：INJ120 28.10%–64.23%、INJ050 14.08%–44.10%、INJ010 1.02%–21.21%。
- 2014 数值：`dispersion["2014_D_GE4"]["INJ010"]`（IQR 16.35、极差 44.34、NL 13.51–SI 57.85）。`dispersion["2014_FAT"]["INJ120"]`（73.24、DE 0.00–CZ 73.24）。

## 九、表 8 与正文 3.8 节来源（敏感性）

| 分析 | JSON 路径 | 稿件数值 |
|---|---|---|
| 分母 s13 | `sensitivity.denominator.composition_key_medians`。`paired_key["2024"]["s13"]`、`["2014"]["s13"]` | 2024 +39.15/+19.04/−38.32。2014 +29.30/+22.90/−32.99 |
| 分母 TOTAL | `paired_key` 的 `total` | 2024 +38.76/+18.36/−38.51。2014 +24.27/+21.39/−32.60 |
| UNK 10% / 5% | `sensitivity.unk_threshold["2024_thr10"/"2024_thr05"/"2014_thr10"/"2014_thr05"]` | 2024 10% +43.06/+20.72/−38.12（n 26/19）。2024 5% +46.65/+18.96/−32.92（n 25/14）。2014 10% +23.73/+28.69/−30.05。2014 5% +21.38/+28.28/−29.90 |
| FAT 计数门槛 | `sensitivity.fat_count_threshold["2024_ge20"/"2024_ge10"/"2014_ge20"/"2014_ge10"]` | 同表 3 正文所列 |
| 2014 b 旗标剔除 | `sensitivity.b_flag_2014_exclusion` | 2014 D_GE4 n=24 INJ010 41.37%、INJ050 3.71%。FAT n=22 INJ120 41.15%、INJ050 28.37%。配对 n=22 +39.76/+24.61/−39.76。D_GE4 变化 n=23 +2.65/−0.29/+0.13。FAT 变化 n=17 +1.17/−3.35/+6.48 |
| 固定共同面板 | `sensitivity.fixed_common_panel.D_GE4/FAT` | 27 国 2024 中位 41.86%/2.79%/1.49%。19 国 FAT 3.45%/25.00%/43.59% |
| 留一国家 | `sensitivity.leave_one_country.paired_2024` / `paired_2014` 的 `range` | 2024 +43.06–+46.44、+19.19–+20.72、−39.35 至 −38.12。2014 +37.32–+38.36、+24.61–+26.49、−38.77 至 −36.45 |
| 行业筛选口径对照 | `sensitivity.industry_filter_compare.D_GE4/FAT` | D_GE4 最大绝对差 2.86（INJ010）与 0.06（INJ120），首位不变。FAT 0.00 与 16.67，首位变化 B、N、O |
| 两年合并行业 FAT 谱 | `sensitivity.industry_fat_pooled_2014_2024` | 首位 INJ120 3 个、INJ050 8 个。INJ120 合并份额 14.44%–44.23% |
| 计数加权 | `sensitivity.count_weighted` | 2024 +37.68（CI 18.69–54.39）、+20.36（15.42–24.78）、−33.12（−39.89 至 −27.20）。2014 +30.00/+20.51/−31.68。加权变化 D_GE4 −1.41/+2.62/+0.17，FAT +1.61/−2.37/+5.79 |
| EU27 基准 | `sensitivity.eu27_benchmark` | 2024 D_GE4 30.71/27.61/21.31/1.01。2024 FAT 8.35/0.83/28.65/32.83。与主样本中位差 +11.09/−18.45/+0.48 与 −5.01/−3.97/+12.30。2014 D_GE4 32.18/28.67/19.92/0.83。2014 FAT 6.80/0.77/30.13/29.19 |
| 全有效样本首位 | `sensitivity.leading_type_allvalid_sensitivity` | D_GE4 首位变化 H、J、S。并列 D、H、J、K、P、S。FAT 首位变化 B、N。并列 A、B、M、O |
| 剔除 DE、IS、IT | `sensitivity.exclude_DE_IS_IT` | D_GE4 n=25 INJ010 41.86%。FAT n=18 INJ120 47.47%。配对 n=18 +46.61/+19.96/−39.46 |

## 十、对账结果

- `check_numbers_v01.py`：表 1 至表 7 全部行由脚本从 `results_stage2.json` 独立重算后逐行核对。表 8 与正文 3.8 节关键值、3.2 至 3.7 节引用值、P1 至 P5、S1 与主要 q 值逐项核对。摘要 200 词、关键词 6 个、20 条文献（3 条 PSEP 本刊自引）、8 表、5 图注。运行结果：`abstract_words=200 references=20 psep_self_citations=3`，`FAILS 0`。
- 与阶段 2 的 `结果.md` 数值逐项一致（本轮未修改阶段 2 任何文件）。`composition_2024` 与 `paired_fat_minus_ge4` 的 2024 数值与阶段 1 `stage1_injury_industry_check.json` 一致（阶段 2 构建断言 72 项与主分析断言 34 项均 0 失败）。
- 图 1 至图 5 的源数据 CSV 由 `figures/verify_figures.py` 核对（164 项检查 0 失败）。`figures/figure_sources.json` 与 `figures/figure_captions.md` 与稿件 Figure legends 一一对应。
- 残留核对：稿件中未出现 round-011 专有数值（如 28.77、+6.45），未出现草稿残留标记，未出现 `INJ035` 等错码。


## v0.2 新增数字来源（2026-12-25 20:46 追加，v0.2 相对 v0.1 的改动见 修订说明_v0.2.md）

- 稿件：`Manuscript_draft_v0.2.md`。新增数字均来自 `results_v02_addendum.json`（`addendum_v02.py` 只读阶段 2 `injury_industry_panel.csv` 与 `results_stage2.json` 复算，91 项断言 0 失败，`check_numbers_v02.py` 独立重算，FAILS 0）。
- 官方上报总数（TOTAL）分母国家主样本中位（`composition_by_denominator[year_sev].total[cat].median`）：2024 D_GE4 INJ010 39.93、INJ030 24.55、INJ020 17.47、INJ050 2.80、INJ120 1.38，2024 FAT INJ120 41.25、INJ050 22.59、INJ020 5.49、INJ080 4.19、INJ010 3.15，2014 D_GE4 INJ010 40.02、INJ030 24.42、INJ020 15.12，2014 FAT INJ120 24.69、INJ050 23.93、INJ080 5.56。Table 2B 逐格 = `composition_by_denominator` 的 s12 与 total 中位乘 100 保留 2 位。
- TOTAL 分母同国同年配对差（`paired_total_denominator[year][cat]`）：2024 INJ120 +38.76（CI 17.07–50.12，17/1/2，q 0.0008）、INJ050 +18.36（CI 12.90–23.51，18/2，q 0.0009）、INJ010 −38.51（CI −43.56 至 −27.13，1/19，q 0.0006），2014 INJ120 +24.27（CI 21.38–38.39）、INJ050 +21.39（CI 11.47–27.91）、INJ010 −32.60（CI −41.16 至 −24.53）。Table 3B 逐格 = `paired_total_denominator` 的 12 类 median/ci95/n_pos/n_neg/n_zero/q_wilcoxon_bh。
- 主趋势样本（剔除 2014 断序列旗标且两年主样本，`trend_restricted_bflag[sev]_s12`，n = 23 与 17）：D_GE4 INJ010 +2.65（16/7，CI 0.33–4.73，p 0.0516，q 0.2064）、INJ120 +0.13（13/8，CI −0.07 至 0.33，p 0.3219，q 0.5355）、INJ050 −0.29（7/16，CI −1.07 至 −0.02，p 0.1070，q 0.3210）、INJ030 −0.60、INJ020 +0.01、INJ040 −0.19（p 0.0480，q 0.2064）、INJ060 −0.20（p 0.0186，q 0.2064），FAT INJ120 +6.48（11/4/2，CI 0.00–21.37，p 0.0409，q 0.1636）、INJ010 +1.17（13/2/2，CI 0.03–3.10，p 0.0268，q 0.1636）、INJ050 −3.35（7/10，CI −9.94 至 3.88，p 0.2011，q 0.4826）、INJ080 −1.11（p 0.0356，q 0.1636）。TOTAL 分母受限样本：D_GE4 INJ010 +2.94、INJ050 −0.20、INJ120 +0.13，FAT INJ010 +1.15、INJ050 −2.70、INJ120 +5.16（`trend_restricted_bflag[sev]_total`）。Table 4B 逐格 = `trend_restricted_bflag[sev]_s12`。
- 无限定共同面板（Table 4，与 v0.1 同）：`change_2014_2024`（D_GE4 n = 27、FAT n = 19），v0.2 §3.4 与 §4 所引 +2.06、−0.66、+0.22、+5.97、−3.18、+1.17 及其 CI/p/q 均同 v0.1 第 4 节来源。
- 小计数范围更正：`industry_FAT["2024"]` 的 lt10 与 n：F 8/18、I 13/13、O 14/15，v0.2 写「8/18 in F to 14/15 in O」（v0.1 的 13/13 in I 为错值，已更正）。
- 摘要数字：v0.2 摘要 199 词，数字与正文一致（`check_numbers_v02.py` 断言）。


## v0.3 改动说明（2026-12-25 21:03 追加）

- 稿件：`Manuscript_draft_v0.3.md`（98,111 字符，645 行，摘要 196 词）。相对 v0.2 只改表述、名义与描述性标注、EU27 基准定位并新增不含新数字的中国适用性段；表 1 至表 8 与 Table 2B、3B、4B 数值行、图件源数据与图注、20 条文献与引用关系、作者块与声明留空均未改。`check_numbers_v03.py` 继承 v0.2 全部数字与引文断言并新增 16 项 v0.3 断言，FAILS 0。
- 变动位置：摘要 L15（nominal q < 0.05; descriptive 与末句缩短）；§3.6 L123（nominal q < 0.05）；§3.5 L109 与 L111（去 highest/lowest 排序措辞，改 observed largest/smallest 并加描述性说明）；§3.8 L143 与 Table 8 注 L627（EU27_2020 外部基准定位）；Table 5 注 L514（largest country median）；§4 新增 L161 中国适用性段（不含新数字）；页脚 L645。
- 生成脚本 `make_v03.py` 12 处唯一命中替换 0 失败（`make_v03_check.json`）；门禁 `门禁核验_v0.3.md`。
