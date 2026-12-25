# 阶段 2 · 数据字典：Eurostat ESAW 行业×伤害类型构成与严重度梯度（round-012 候选 1）

> 2026-12-25 ｜ 数据源：Eurostat `hsw_n2_07`（Accidents at work by NACE Rev. 2 activity and type of injury，DOI 10.2908/HSW_N2_07，数据集更新 2026-09-25）｜ 面板：`injury_industry_panel.csv`（1364 行 × 61 列）｜ 构建：`build_injury_industry_panel.py`（离线只读阶段 1 缓存 `阶段1-Eurostat伤害类型行业/_cache/hsw_n2_07_NR_2014_2024.json`，无联网）｜ 对账：`results_stage2_build.json`（72 项断言，0 失败）｜ 口径元数据：`dict_meta.json`

## 1. 数据提取口径

- 数据集与维度：`freq` = A，`nace_r2` 取 TOTAL 与 21 个 NACE Rev.2 一级大类 A 至 U（共 22 类，不含 A_C-N 与 UNK 行），`injury` 取 TOTAL、12 个已指明类别 INJ010 至 INJ120、OTH、UNK（共 15 类），`severity` = D_GE4（非致死，事故后 4 个完整日历日以上缺勤）与 FAT（致死），`unit` = NR（计数），`geo` 为 31 个国家码，`time` = 2014 与 2024。
- 国家码：BE、BG、CZ、DK、DE、EE、IE、EL、ES、FR、HR、IT、CY、LV、LT、LU、HU、MT、NL、AT、PL、PT、RO、SI、SK、FI、SE、IS、NO、CH、UK。EU27_2020、EU28、EU27_2007、EU15 四个聚合代码不进面板，分析时可直接从阶段 1 缓存读取 EU27_2020 汇总行。
- 年份选择：2014 为数据集可比的早期完整年，2024 为最新完整年。2014 年含 UK，2024 年 UK 无数据行。DE、IS、IT 等国的报告状态在 2014 与 2024 之间变化，均以此两年实际报告值为准。
- 旗标：`status` 字段原样保留在缓存中。2014 年 BE、EL、FR、NL、NO 五国的全部行业乘伤害类型单元格带 b 旗标（序列断点），2024 年国家层面无任何旗标。面板把每个 geo-year-nace-severity 行内出现的旗标记为布尔列 `flag_b_*`、`flag_e_*`、`flag_u_*`，并在国家年 TOTAL 行记 `cy_flag_b_*`。

## 2. 面板结构

- 行定义：一行 = `geo` × `year` × `nace`，共 31 国 × 2 年 × 22 个 NACE 代码 = 1364 行。2024 年 UK 的 22 行保留在网格中，`has_data = 0`，计数字段为空。
- 国家年资格列：`cy_valid_ge4`、`cy_main_ge4`、`cy_flag_b_ge4`、`cy_valid_fat`、`cy_main_fat`、`cy_flag_b_fat` 由该国家年 `nace = TOTAL` 行计算，并重复写到该国家年其余 21 个行业行，便于行业层按同一国家年主样本筛选。

| 列组 | 列名 | 含义 |
|---|---|---|
| 身份 | `geo`, `year`, `nace`, `nace_label`, `has_data` | 国家码、年份、NACE 代码（TOTAL 或 A 至 U）、NACE 英文标签、该 geo-year-nace 是否有数据 |
| 计数 | `t_SEV`, `s12_SEV`, `s13_SEV`, `oth_SEV`, `unk_SEV`, `c_injXXX_SEV` | SEV 为 `ge4` 或 `fat`。`t` 为 injury=TOTAL 计数，`s12` 为 12 类已指明伤害之和，`s13` 为 `s12 + OTH`，`oth` 与 `unk` 为 OTH 与 UNK 计数，`c_injXXX` 为 12 个类别各自计数 |
| 完整度 | `nsp_SEV`, `cov12_SEV`, `cov13_SEV` | `nsp = unk / t`，`cov12 = s12 / t`，`cov13 = s13 / t`，`t = 0` 时为空 |
| 旗标 | `flag_b_SEV`, `flag_e_SEV`, `flag_u_SEV` | 该行是否有 b、e、u 旗标（0 或 1） |
| 行级资格 | `valid_SEV`, `main_SEV` | `valid` 为 `t > 0` 且 `s12 > 0`，`main` 为 `valid` 且 `unk <= 0.20 * t`（按该行业行自身口径，与阶段 1 行业层 `main_unk20` 一致） |
| 国家年资格 | `cy_valid_ge4`, `cy_main_ge4`, `cy_flag_b_ge4`, `cy_valid_fat`, `cy_main_fat`, `cy_flag_b_fat` | 由该国家年 TOTAL 行计算的国家年有效、主样本与 b 旗标标记，行业层主分析沿用国家年主样本口径时使用 |

## 3. 派生口径定义

- 有效国家年（`cy_valid`）：`TOTAL > 0` 且 12 类伤害合计 `s12 > 0`。2024 年 FAT 的 IE（总数 29 起，全部为 UNK）与 LU（总数 4 起，全部为 OTH，12 类合计为 0）不满足 `s12 > 0`，属无效国年，单列不进任何剖面与配对。
- 主样本国家年（`cy_main`）：`cy_valid` 且 `unk / TOTAL <= 0.20`。20% 为阶段 1 约定的主门槛，源自官方文件关于未指明比例偏高会压低已分类份额的说明。
- 主分母：12 类已指明伤害合计 `s12`（`sum12`）。敏感性分母为 `s13`（12 类加 OTH 的已知合计）与 `TOTAL`（官方上报总数，包含未指明伤害类型）。
- 国家层面份额：`c_injXXX / s12`，仅对主样本国家年定义。行业层份额同理按该行业行的计数与分母计算。
- b 旗标敏感性：2014 年 BE、EL、FR、NL、NO 五国全部单元格带 b 旗标，2014 至 2024 同国配对变化须剔除五国后复算，2014 年横断面主样本也须并列报告剔除 b 旗标五国后的中位。

## 4. 样本流（国家层面 TOTAL 行）

| 年-严重度 | 有 TOTAL > 0 | 有效 valid | 主样本 main（UNK ≤ 20%） | 主样本排除国家 | 阈值 10% | 阈值 5% |
|---|---|---|---|---|---|---|
| 2014 D_GE4 | 31 | 31 | 28 | CH、NO、SE | 27 | 25 |
| 2014 FAT | 31 | 31 | 25 | CH、DK、FR、LU、NO、SE | 18 | 16 |
| 2024 D_GE4 | 30 | 30 | 28 | CH、NO | 26 | 25 |
| 2024 FAT | 30 | 28（IE、LU 无效） | 20 | BE、CH、CZ、DK、FR、HR、IE、IT、LU、NO | 19 | 14 |

- 2024 年主样本 FAT 仅 20 国，且 FAT 的 UNK 份额系统性高于 D_GE4（2024 年 FAT 有 10 国 UNK 超过 10%，D_GE4 仅 4 国）。FAT 端对 UNK 门槛高度敏感，分析须并列报出 10% 与 5% 门槛样本。
- 2014 年 D_GE4 与 FAT 主样本均 28 国与 25 国，2024 年 D_GE4 与 FAT 主样本 28 国与 20 国。两年都进主样本的共同国家数 D_GE4 27 国、FAT 19 国，用于十年配对变化。

## 5. 行业层样本（2024 年 main 行口径）

- 2024 年 D_GE4 行业层 21 个一级大类全部有可算国家，每个行业的主样本国家数在 26 至 28 国之间（T 13 国、U 14 国，L 26 国，K 27 国，其余 27 至 28 国）。
- 2024 年 FAT 行业层主样本国家数：A 17、B 10、C 20、D 9、E 12、F 18、G 13、H 19、I 13、J 5、K 4、L 6、M 11、N 16、O 15、P 9、Q 8、R 6、S 9、T 3。达到 10 国门槛的行业为 A、B、C、E、F、G、H、I、M、N、O 共 11 个，其余 10 个行业只进补充表。U 在 2024 年 FAT 主样本无行。
- 行业层 FAT 计数很小：阶段 1 报 2024 年主样本行业 FAT 中位计数最高为 F 13.5 起、H 9 起、C 7 起，多个行业中位仅 1 至 4 起。行业层 FAT 分析须设定国家计数门槛并把小计数国家清单写入结果表注。

## 6. 对账与已知例外

- 构建脚本对阶段 1 `stage1_injury_industry_check.json` 做 72 项断言，全部通过（`results_stage2_build.json` 的 `n_failed = 0`）。对账项包括：行数 1364、国家 31、年份 2、NACE 22、2024 年 UK 无数据、四个年-严重度的主样本国家集合与阈值国家数、all_valid 与 main 的 INJ010、INJ030、INJ050、INJ120 中位份额、2024 D_GE4 的 UNK 中位 1.13% 与最大 95.21%、2024 FAT 的 IE 全 UNK 与 LU 全 OTH、2014 五国 b 旗标集合、2024 年行业层 11 个 FAT 行业名单（A、B、C、E、F、G、H、I、M、N、O）与 A 17、F 18、C 20 国计数、2024 D_GE4 行业 C 的 INJ010 中位 46.45%、H 的 INJ030 33.01%、O 的 INJ030 37.42%，2024 FAT 行业 H 的 INJ120 52.08%、F 的 39.17%、C 的 33.33%（后六项为 all_valid 口径，与阶段 1 检查一致）。
- 阶段 1 检查中的 2024 FAT 行业 H INJ120 52.08% 为全有效样本口径，主样本口径的数值待阶段 3 之前由 `analysis.py` 输出。
- 与相邻在投稿件的区别：0602（IH-2026-0602-OA）用同数据集 `hsw_mi07` 做全国层伤害类型单维构成，0600（IH-2026-0600-OA）用 `hsw_n2_05` 做行业单维构成，本篇为行业乘伤害类型联合剖面并聚焦同国严重度配对差与 2014 至 2024 变化，写作须逐一点名区分。
- 缺失与未报告：2024 年 UK 无行，2014 年含 UK，共同国家不含 UK。数据集中不存在负值，所有计数为整数或缺失。
