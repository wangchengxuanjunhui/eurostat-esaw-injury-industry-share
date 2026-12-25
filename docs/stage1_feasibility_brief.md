# Eurostat ESAW 行业×伤害类型构成与严重度梯度：阶段 1 正式查新与可行性简报（round-012 候选 1）

> 日期：2026-12-25 ｜ 性质：阶段 1 正式查新与数据可行性核查
> 数据依据：同目录 `stage1_injury_industry_check.py`、`stage1_injury_industry_check.json`、`_cache/hsw_n2_07_NR_2014_2024.json`（Eurostat API 只读取数，unit=NR，severity=D_GE4 与 FAT，time=2014 与 2024，全部 nace_r2 与 injury 类别，未改任何稿件、台账或锁）
> 检索工具与时间：paper_search（OpenAlex、Crossref、PubMed、Europe PMC、arXiv）、paper_insight_search（Crossref、arXiv，OpenAlex 与 Semantic Scholar 限流）与 reference_verify，2026-12-25

## 1. 检索式与覆盖

- 检索式 A：`Eurostat ESAW type of injury industry fatal non-fatal occupational accidents European countries comparison`，OpenAlex、Crossref、Europe PMC、arXiv 返回 10 条。
- 检索式 B：`distribution of type of injury occupational accidents by economic activity severity fatal non-fatal`，OpenAlex、Crossref、Europe PMC、arXiv 返回 10 条。
- 检索式 C：`ESAW Eurostat accidents at work type of injury multiple injuries fatal non-fatal Europe`，OpenAlex、Crossref、Europe PMC、PubMed 返回 10 条。
- 检索式 D：`injury type profile by industrial sector occupational accidents fatal versus non-fatal cross-country`，OpenAlex、Crossref、Europe PMC、PubMed 返回 10 条。
- paper_insight_search 检索式：`occupational accident injury type industry NACE cross-country comparison Eurostat ESAW fatal non-fatal shares`，Crossref 返回 12 条，OpenAlex 与 Semantic Scholar 返回 HTTP 429 限流。
- 检索缺口如实记录：Semantic Scholar 与 OpenAlex 在本轮多次限流未返回，Google Scholar、arXiv 独立检索与 CNKI 本轮未跑，写作阶段补检，不在方法中宣称全库穷尽。round-012 雷达阶段已用 2 组 search_papers 与 2 组 paper_insight_search 快速查新，检索结果与本轮一致，未检出直接同题论文。
- 官方统计产品核对：Eurostat Statistics Explained 站点公告 2026-12-23 至 2027-01-04 临时停服，本轮无法读取原文。round-012 雷达阶段的搜索结果缓存片段记录伤害类型文章 Figure 5 已给出 EU 2023 年 10 个选定行业的非致死伤害类型分布，其中 7 个行业以伤口浅表伤居首，公共管理国防、运输仓储、卫生社会工作以脱位扭伤份额更高。该片段只作方向性记录，写作前须在站点复服后读原文核实，不得把缓存片段当正式文献引用。

## 2. 检出的邻近文献与官方统计产品

| 来源 | 做了什么 | 与本篇的差别 |
|---|---|---|
| [Statistical indicators for accidents at work in construction sector according to the part of body injured and types of injuries](https://doi.org/10.22190/fuwlep2301011m)（Mitrevska 等 2023，Facta Universitatis，Crossref/OpenAlex 核，reference_verify VERIFIED） | 用 ESAW 统计 EU-28 2017 年建筑业非致死与致死事故的受伤部位与伤害类型构成 | 单一行业（建筑），EU 汇总口径，不做 21 个行业的跨国国家层面比较，也不做同国年致死减非致死配对差与十年变化 |
| [Multiple Fatal Accidents at Work in Italy: How They Occur and Causal Factors for Identifying Specific Prevention Measures](https://doi.org/10.23749/mdl.2026.18027)（Manni 等 2026，La Medicina del Lavoro，reference_verify VERIFIED） | 分析意大利近年来多受害者致死工伤事故的发生方式与原因 | 单国，关注多受害者致死事件的原因，不做伤害类型构成比较 |
| [Fatal and non-fatal occupational accidents: identical versus differential causation](https://doi.org/10.1016/0925-7535(92)90011-n)（Salminen 等 1992，Safety Science，reference_verify VERIFIED） | 比较致死与非致死职业事故的原因是否相同 | 关注事故原因而非伤害类型构成，年代早，无跨国行政数据配对 |
| [Variation in Eurostat and national statistics of accidents in agriculture](https://doi.org/10.15159/ar.19.190)（Merisalu 等 2019，reference_verify VERIFIED） | 比较 Eurostat 与各国农业事故统计的差异与报告口径 | 限农业，关注统计数据差异，不做行业乘伤害类型谱 |
| [The added value of the new ESAW/Eurostat variables in accident analysis in the mining and quarrying industry](https://doi.org/10.1016/j.jsr.2008.10.009)（Jacinto 与 Guedes Soares 2008，Journal of Safety Research，reference_verify VERIFIED） | 展示 ESAW 新变量在采矿采石业事故分析中的用途 | 单行业方法学应用，不是跨国国家层面的构成比较 |
| [European Countries Social and Working Conditions Association with Fatal and Non-fatal Occupational Accidents](https://doi.org/10.1007/978-3-319-60525-8_10)（Coelho 2017，AISC，reference_verify VERIFIED） | 用 Eurostat 数据做国家社会与劳动条件同致死与非致死事故的关联 | 分析国家宏观条件，不涉伤害类型维度 |
| [Fatal Occupational Injuries in Cross-National Perspective: Panel Evidence from 46 Countries, 2008–2024](https://doi.org/10.1016/j.shaw.2026.08.006)（Isik 2026，Safety and Health at Work，reference_verify VERIFIED） | ILOSTAT 46 国致死伤害率面板与制度决定因素 | 国家总率面板，无伤害类型构成 |
| [Occupational injury patterns in a hospital-based cross-sectional study in Türkiye: sectoral characteristics, injury profiles, and determinants of multiple injuries (2019–2023)](https://doi.org/10.1186/s13690-026-02121-9)（Aydoğan 等 2026，Archives of Public Health，reference_verify VERIFIED） | 土耳其单家医院 402 例职业伤害的行业特征与多处损伤决定因素 | 单国医院样本，非欧洲行政数据跨国比较 |
| [Accidents at work statistics on causes and circumstances](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Accidents_at_work_-_statistics_on_causes_and_circumstances)（Eurostat Statistics Explained，round-012 缓存片段，站点停服未重取） | 给出 EU 2023 年 10 个选定行业的非致死伤害类型分布 | 只有 EU 合计与 10 个选定行业，没有国家层面分布、国家间异质性、同国致死减非致死配对差与 2014 至 2024 同国变化 |

## 3. 查新判定

- 直接同题未检出：四组 paper_search 与 paper_insight_search 在可返回范围内均未检出以 ESAW `hsw_n2_07` 做 21 个行业乘 12 类伤害类型的跨国国家层面构成比较、同国年致死减非致死配对差与 2014 至 2024 年配对变化的同行评议论文。
- 最接近的文献是 Mitrevska 等 2023：该文用 2017 年 EU-28 建筑业数据给出受伤部位与伤害类型统计，范围限于单一行业与 EU 汇总。官方产品为 EU 合计加 10 个选定行业的非致死图，缺少国家层面分布、21 个行业全谱、致死与非致死的同国配对以及时间变化。
- 官方产品与邻近文献共同留下的空位：① 国家层面 21 个 NACE 一级行业各自的伤害类型构成分布与国家间离散度。② 同国年致死事故减非致死事故的伤害类型谱配对差，即伤口与脱位扭伤份额下降、多处损伤与脑震荡内部损伤份额上升的幅度。③ 2014 至 2024 年同国配对变化。④ 未指明伤害类型份额 UNK 的报告完整性本身作为实质信息，须逐国披露与筛选。
- 与在投论文的区分：本流水线在投 ESAW 系列稿中，0602（IH-2026-0602-OA）用 `hsw_n2_07` 做全国层伤害类型单维度构成，0600（IH-2026-0600-OA）用 `hsw_n2_05` 做行业单维度构成，0596 用 `bodypart`，0599 用 `modinj`，0592 用 `deviation`，05713（Safety Science 在审）用 `wrkenv`，0594 用 ISCO 职业，0590 企业规模，0593 缺勤时长，0589 总体率趋同，0591 年龄梯度。本篇是行业乘伤害类型的联合剖面，主结局是同国严重度配对差与行业重伤谱，须在引言、方法与限制中正面区分全国伤害类型单维稿与行业单维稿。
- 新颖性缺口定位：现有研究只到 EU 汇总与单一行业描述，缺少国家层面行业特异伤害谱、同国年致死与非致死配对差与十年同国变化。增量属同数据源结局构成维度的交叉切片，创新性中等偏窄，须按探索性描述性生态分析定位，不宣称首次或因果。

## 4. 数据实测结果与口径风险

数据源：Eurostat `hsw_n2_07`，label 为 Accidents at work by NACE Rev. 2 activity and type of injury，数据集更新日期 2026-09-25，DOI 10.2908/HSW_N2_07。维度为 freq、nace_r2（TOTAL、A_C-N、21 个一级大类 A 至 U、UNK 共 24 类）、injury（TOTAL、INJ010 至 INJ120 共 12 个已指明类别、OTH、UNK 共 15 类）、severity（取 D_GE4 与 FAT）、unit（NR）、geo（31 个国家码加 EU 汇总代码）、time（本轮取 2014 与 2024）。本核查脚本 33 项断言 0 失败，与 round-012 雷达的全部 2024 年数值逐项相等。

### 4.1 旗标与报告概览

- 旗标：2024 年 D_GE4 与 FAT 在国家层面均无任何旗标。2014 年 b 旗标覆盖 BE、EL、FR、NL、NO 五国的全部行业乘伤害类型单元格，D_GE4 计 1,574 格、FAT 计 957 格，表示序列断点。2014 年基线的 b 旗标是 round-012 雷达当时只取 2024 年数据未发现的新事实，阶段 2 须把这五国列为断点敏感性，或在同国十年变化分析中剔除后复算。
- 国家覆盖：2024 年 TOTAL 计数大于零的国家 D_GE4 30 国、FAT 30 国，2014 年两类 31 国。2014 年含 UK，2024 年 UK 已无数据行，其余国家相同。
- 完整度（12 类伤害加 OTH 之和除以 TOTAL）：2024 年 D_GE4 中位 98.87%，最小 4.79%（CH，未指明 95.21%）。FAT 中位 95.97%，最小 0%（IE，未指明 100%）。2014 年 D_GE4 中位 98.79%，FAT 中位 95.44%。
- 未指明伤害类型份额（UNK 除以 TOTAL）：2024 年 D_GE4 中位 1.13%，最高为 CH 95.21%、NO 82.98%、IE 14.77%、DK 13.42%。2024 年 FAT 中位 4.03%，最高为 IE 100%、FR 74.10%、NO 64.00%、DK 62.50%、HR 56.25%、CH 42.59%、IT 32.16%、CZ 27.14%、BE 25.00%、LV 20.00%。FAT 的未指明份额系统性高于 D_GE4，2024 年 FAT 有 10 个国家的 UNK 份额超过 10%，D_GE4 只有 4 个。

### 4.2 样本门槛与候选主样本

- 以 UNK 除以 TOTAL 不高于 20% 且 12 类伤害合计大于零为候选主样本：2024 年 D_GE4 28 国，排除 CH 与 NO。2024 年 FAT 20 国，排除 BE、CH、CZ、DK、FR、HR、IE、IT、LU、NO。2014 年 D_GE4 28 国，排除 CH、NO、SE。2014 年 FAT 25 国，排除 CH、DK、FR、LU、NO、SE。
- 另有两个零份额国家要分开记录：2024 年 FAT 的 IE 总数 29 起全部记为未指明，已属全 UNK。2024 年 FAT 的 LU 总数 4 起全部记为 OTH，即 12 类已指明伤害合计为零，因此按 12 类合计分母算份额时也不进入剖面。两者均须在样本流中单列。
- 门槛敏感性（候选主样本国家数）：2024 年 D_GE4 在 UNK 不高于 10% 与 5% 时为 26 国与 25 国，FAT 为 19 国与 14 国。2014 年 D_GE4 为 27 国与 25 国，FAT 为 18 国与 16 国。主样本 FAT 仅 20 国，门槛改 10% 后降到 19 国，说明 FAT 端的国家样本对 UNK 门槛高度敏感，阶段 2 须把门槛选择写成明确规则并给出逐门槛样本清单。

### 4.3 国家层面构成（12 类伤害合计分母，候选主样本 UNK 不高于 20%）

- 2024 年 D_GE4（n = 28）国家中位份额：INJ010 伤口与浅表伤 41.81%（IQR 31.63 至 47.39），INJ030 脱位扭伤 25.40%（19.92 至 35.21），INJ020 骨折 18.16%（12.77 至 25.14），INJ050 脑震荡与内部损伤 2.87%（1.40 至 6.55），INJ060 烧烫伤冻伤 2.13%，INJ120 多处损伤 1.49%（0.46 至 1.92），其余六类均低于 1%。
- 2024 年 FAT（n = 20）国家中位份额：INJ120 多处损伤 45.13%（20.53 至 58.31），INJ050 脑震荡与内部损伤 24.68%（20.00 至 29.84），INJ020 骨折 6.45%（0.00 至 14.77），INJ080 溺水窒息 4.90%（0.00 至 6.65），INJ010 伤口 3.34%（0.81 至 8.71），其余各类中位为 0。
- 2014 年 D_GE4（n = 28）：INJ010 41.26%，INJ030 25.44%，INJ020 17.58%，INJ050 4.90%，INJ060 2.58%，INJ120 0.85%。
- 2014 年 FAT（n = 25）：INJ120 38.46%（19.18 至 50.58），INJ050 30.08%（15.59 至 39.70），INJ080 7.14%，INJ020 6.25%，INJ060 2.63%，INJ010 2.62%。
- 与雷达全有效样本对照（2024 年，未设 UNK 门槛）：D_GE4 30 国，INJ010 41.81%、INJ030 26.32%、INJ020 18.07%、INJ050 2.87%。FAT 28 国，INJ120 38.75%、INJ050 25.87%、INJ020 9.12%、INJ080 5.43%、INJ010 3.39%。FAT 的 INJ120 与 INJ050 中位在筛选前后变化约 1 至 6 个百分点，方向不变，幅度受高 UNK 国家影响明显。
- 分母敏感性（候选主样本，2024 年）：D_GE4 用 12 类分母、加 OTH 的已知分母、TOTAL 分母时，INJ010 中位为 41.81%、40.56%、39.93%，INJ030 为 25.40%、24.84%、24.55%。FAT 的 INJ120 中位为 45.13%、41.25%、41.25%，INJ050 为 24.68%、23.41%、22.59%。2014 年 FAT 的 INJ120 为 38.46%、29.41%、24.69%，INJ050 为 30.08%、26.03%、23.93%。分母换 TOTAL 会把未指明份额压进分母，FAT 端下降更大，阶段 2 须锁定 12 类合计为主分母并把另两种列为敏感性。

### 4.4 同国年致死减非致死配对差（TOTAL 全行业，候选主样本）

- 2024 年配对 20 对（两边均 UNK 不高于 20%，年份 2024）：INJ120 中位差 +44.75 个百分点，17 对为正、1 对为负。INJ050 +19.96 个百分点，18 正 2 负。INJ080 +4.86 个百分点，13 正 3 负。INJ110 触电 +1.94 个百分点，11 正 7 负。INJ010 −38.73 个百分点，1 正 19 负。INJ030 −20.88 个百分点，1 正 19 负。INJ020 −16.37 个百分点，3 正 17 负。INJ060 −1.12 个百分点，8 正 12 负。
- 2014 年配对 25 对：INJ120 +38.34 个百分点，21 正 1 负。INJ050 +24.70 个百分点，23 正 2 负。INJ080 +7.14 个百分点，20 正 3 负。INJ010 −38.05 个百分点，1 正 24 负。INJ030 −22.01 个百分点，2 正 23 负。INJ020 −11.09 个百分点，3 正 22 负。
- 配对跨度极大：2024 年 INJ120 差值最小 −0.20 个百分点、最大 +98.25 个百分点，INJ050 最大 +74.87 个百分点，INJ010 最小 −62.68 个百分点、最大 +17.93 个百分点。2014 年 INJ050 最大 +98.95 个百分点，INJ120 最大 +72.96 个百分点。须报国家区间与计数门槛敏感性，不能只报中位。

### 4.5 2014 至 2024 同国配对变化（候选主样本，两年均 UNK 不高于 20%）

- D_GE4 共同国家 27 国：INJ010 中位 +2.06 个百分点，17 升 10 降。INJ050 −0.66 个百分点，8 升 19 降。INJ030 −0.60 个百分点，13 升 14 降。INJ120 +0.22 个百分点，16 升 8 降。INJ040 −0.11 个百分点。
- FAT 共同国家 19 国：INJ120 中位 +5.97 个百分点，12 升 4 降。INJ010 +1.17 个百分点，14 升 3 降。INJ050 −3.18 个百分点，8 升 11 降。INJ080 −1.11 个百分点，4 升 12 降。FAT 共同国家从 25 国降到 19 国，主因 2024 年 FAT 高 UNK 国家被筛出。该变化结果须对照 2014 年 b 旗标五国（BE、EL、FR、NL、NO）剔除后的敏感性，因为 BE、FR、NL 进入 2014 年配对，BE 与 FR 又因 UNK 超过门槛被排除在 2024 年 FAT 主样本之外。

### 4.6 行业层剖面与配对差（2024 年，候选主样本）

- D_GE4 行业层 21 个一级大类全部有 13 至 28 国可算。首位伤害类型为 INJ010 的行业 16 个，包括制造业 C 46.45%、批发零售 G 45.62%、住宿餐饮 I 43.84%、供水污水 E 38.41%、行政支持 N 38.75%、建筑 F 38.06%、农林渔 A 35.76%、电力 D 33.33%、运输仓储 H 32.79%、信息通信 J 30.77%、其他服务 S 29.84%、其他服务 U 42.39%（仅 14 国）。首位为 INJ030 的行业 5 个：文化体育 R 39.52%、公共管理 O 37.42%、家庭活动 T 36.63%（仅 13 国）、卫生社会 Q 34.03%、教育 P 31.83%。
- 行业首位类型对 UNK 门槛敏感：未设门槛的全有效样本中 H（运输仓储）、J（信息通信）、S（其他服务）由 INJ030 居首，设 20% 门槛后三者转为 INJ010 居首，且差距很窄（H 的 INJ010 32.79% 对 INJ030 30.12%，J 30.77% 对 28.52%，S 29.84% 对 29.39%）。阶段 2 与写作须并列报出前两位份额并按两者之差描述，不得把 H、J、S 写成单一首位。
- FAT 行业层只有 11 个行业在候选主样本中达到 10 国：A 17 国、B 10 国、C 20 国、E 12 国、F 18 国、G 13 国、H 19 国、I 13 国、M 11 国、N 16 国、O 15 国。首位类型：H、F、G、E、C、N、B 为 INJ120，中位为 H 58.33%、F 46.43%、G 42.86%、E 35.42%、C 33.33%、N 25.00%、B 16.67%。A 与 I 为 INJ050，中位 30.00% 与 50.00%。M 与 O 的 INJ010 中位为 0%。其余行业 FAT 国家数不足 10，或行业 FAT 计数过小，不进入行业层 FAT 主比较。
- FAT 行业层计数很小：候选主样本 2024 年行业 FAT 中位计数最高为 F 13.5 起，H 9 起、C 7 起、E 与 G 各 4 起、A 4 起、N 3.5 起、I 1 起、M 1 起、B 1 起、O 2 起。行业层 FAT 中位计数低于 10 起的国家占比在 C 为 13/20、H 为 10/19、F 为 8/18、G 为 7/13、E 为 11/12。行业层 FAT 剖面建立在极小计数上，阶段 2 须以国家计数门槛（如 FAT 总数不少于 10 或 20 起）、多年合并或仅报 H、F、C、G、A 等大行业的方式处理，并把小计数国家清单与处理规则写入分析计划。
- 同国年 FAT 减 D_GE4 的 INJ010 行业配对差（候选主样本）：行政支持 O −23.21 个百分点（15 对，1 正）。运输仓储 H −30.49（19 对，0 正）。采矿 B −30.98（10 对，1 正）。供水污水 E −31.31（12 对，1 正）。行政支持 N −31.73（16 对，1 正）。农林渔 A −33.57（17 对，2 正）。批发零售 G −34.84（13 对，1 正）。建筑 F −36.42（18 对，1 正）。专业科技 M −38.05（11 对，0 正）。制造 C −41.29（19 对，0 正）。住宿餐饮 I −43.00（12 对，1 正）。卫生社会 Q 与教育 P 因不足 10 对被筛出，未设门槛时分别为 −19.98（10 对）与 −22.44（11 对）。
- 同期 INJ120 行业配对差：运输仓储 H +57.45（19 对，16 正），建筑 F +45.64（18 对，14 正），批发零售 G +42.59（13 对，10 正），供水污水 E +34.14（12 对，8 正），制造 C +33.17（19 对，14 正），行政支持 N +22.19（16 对，9 正），农林渔 A +18.71（17 对，10 正）。INJ050 行业配对差：住宿餐饮 I +39.43（12 对，7 正），农林渔 A +23.77（17 对，12 正），运输仓储 H +19.71（19 对，12 正），制造 C +19.41（19 对，13 正），建筑 F +15.83（18 对，13 正）。

### 4.7 口径风险

- 与 0602 全国伤害类型单维稿和 0600 行业构成稿共享同一数据集的相邻维度，审稿可能视为同源切片。本篇增量必须依靠行业特异谱、同国严重度配对差与十年同国变化，引言与讨论须逐一点名两稿并写明差异。
- FAT 端 UNK 偏高，主样本从 30 国降到 20 国，行业层 FAT 只有 11 个行业达到 10 国，中位计数普遍个位数。FAT 结果对国家集、UNK 门槛与计数门槛高度敏感，必须并列报出全有效样本、10% 门槛、5% 门槛与计数门槛敏感性。
- 2014 年 b 旗标覆盖 BE、EL、FR、NL、NO 五国全部单元格，十年同国变化可能混入编码实践变化，须剔除后复算并把差异写入限制。
- 2014 年有 UK、2024 年无 UK，共同国家不含 UK。DE 在两年均报告。2024 年 FAT 的 IE 全 UNK、LU 全 OTH，须在样本流单列。
- 官方 Statistics Explained 站点停服未能读取原文，Figure 5 的 10 行业 EU 2023 非致死伤害类型分布只凭缓存片段记录。写作前须复服后读取原文，确认官方产品的口径与范围。
- 生态描述性设计，不能推到个体层面。所有份额为事故构成份额而非发生率，缺就业与暴露分母，不能解读为风险。

## 5. 阶段性结论

GO（有条件）：直接同题未检出，最接近文献为单一行业与 EU 汇总描述，官方产品为 EU 合计加 10 个选定行业的非致死图，本篇在 21 个行业的国家层面伤害谱、同国年致死减非致死配对差与 2014 至 2024 同国变化上有明确增量空间。本轮新查清两项对研究设计有实质影响的事实：一是 2024 年 FAT 的未指明伤害类型份额显著高于 D_GE4，20% 门槛下 FAT 主样本从 28 国降到 20 国，行业层 FAT 仅 11 个行业达到 10 国。二是 2014 年 BE、EL、FR、NL、NO 五国有序列断点 b 旗标，而 2024 年无任何旗标。进入阶段 2 建 `阶段2-Eurostat伤害类型行业/` 时，数据字典与分析计划须写入以下约束：主分母为 12 类已指明伤害合计，另报加 OTH 已知分母与 TOTAL 分母敏感性。主样本为 TOTAL 大于零、12 类合计大于零且 UNK 除以 TOTAL 不高于 20% 的国家年，逐项列出各门槛排除名单与 IE、LU 例外。主比较年 2014 与 2024，主结局预指定为 2024 年全国层同国 FAT 减 D_GE4 的 INJ120 与 INJ050 份额配对差、INJ010 份额配对差，以及行业层 INJ010 与 INJ120 配对差。次要结局为行业首位伤害类型谱（并列前两位并按差值描述，不做单一首位断言）、2014 至 2024 全国与行业同国配对变化、国家间离散度。行业层 FAT 须设计数门槛与多年合并方案，不达标行业只进补充表。所有配对差用国家配对中位数、bootstrap 置信区间、Wilcoxon 与符号检验，并报国家区间与正负对计数。敏感性须含 UNK 10% 与 5% 门槛、2014 年 b 旗标五国剔除、FAT 计数门槛、2020 年断点单列（若补取中间年份）、EU-27 基准与分母替换。不做因果推断，不宣称首次。目标刊按 2026-12-24 选刊规则三档：首选 Process Safety and Environmental Protection（SCIE，JCR Q1（2025），新锐 2026 工程技术 2 区 TOP，IF 7.9，录用率 66%，约 8 个月，订阅无 APC，来源：期刊登记表 2026-12-24 核，阶段 3 须再核工伤统计稿件对口性），备选 International Archives of Occupational and Environmental Health（SCIE，JCR Q2，新锐 2026 医学 3 区，非 Top，IF 2.7，无 APC，来源：期刊候选池 2026-12-24 核，前稿 IAOE-D-26-01483 已 released），保底 中国安全生产科学技术（北大核心加 CSCD 加科技核心加 RCCSE A+，版面费约 ¥2,700 至 3,000，来源：期刊登记表 2026-12-24 核）或 Journal of Occupational Medicine and Toxicology（SCIE，JCR Q2（2026 版），新锐 2026 医学 3 区与公卫 3 区，非 Top，IF 3.2（2026），录用 40% 至 55%，初审 10 至 16 天，APC $2,890，付费 OA 须作者确认，来源：期刊登记表 2026-12-24 核）。避开在投未决刊 Industrial Health、Safety Science 与 Journal of Safety Research。写作时须补 2 至 3 条目标期刊本刊自引并经 DOI 核验。
