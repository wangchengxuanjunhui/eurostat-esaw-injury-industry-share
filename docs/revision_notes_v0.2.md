# 修订说明 v0.2 · round-012 候选 1（Eurostat ESAW 行业×伤害类型 hsw_n2_07）

> 日期：2026-12-25 ｜ 新稿：`Manuscript_draft_v0.2.md`（96,009 字符，643 行，8 张主表加 Table 2B、3B、4B，5 条图注，20 条文献，摘要 199 词）
> 保留原样：`Manuscript_draft_v0.1.md`（82,982 字符，586 行）｜ 修订生成脚本：`_src/round012_injury_industry/make_v02.py`（32 处唯一命中替换，0 失败，日志 `make_v02_check.json`）
> 补充计算脚本：`addendum_v02.py` → `results_v02_addendum.json`（91 项断言 0 失败，只读阶段 2 面板与 `results_stage2.json`，未改阶段 2 任何文件）
> 回应对象：`对抗自审_v01.md`（门 B 主审 deepseek-v4-pro 判 Reject before submission，四条 P0、五条 P1、四条 P2，二厂商 glm-4-flash 判 Major revision）

## 一、逐条回应

| 门 B 项 | 主审意见要点 | v0.2 处理 | 落点 |
|---|---|---|---|
| P0-1 | PSEP 范围不符（职业伤害流行病学，缺过程/化学/环境工程内容），建议重新框定或改投职业健康与安全期刊 | 按 scope 硬门槛撤下 PSEP，重估目标刊，首选《中国安全生产科学技术》（安全科学与工程 + 职业卫生 + 事故统计），备选《中国安全科学学报》《安全与环境学报》，英文保底 IAOEH 与 JOMT | `目标刊推荐.md`（v0.2 重估版），v0.2 版头写明 target journal re-selection |
| P0-2 | 主分母须如实标签化：12 类份额不是 recorded accidents 份额，把 reported TOTAL 或完整病例分母作为共同主分母 | 12 类合计（s12）与官方上报总数（TOTAL）并列为 co-primary denominators：方法 2.1 改写，新增 Table 2B（2014/2024 × D_GE4/FAT × 12 类 s12 与 TOTAL 中位份额）与 Table 3B（TOTAL 分母下 2014/2024 配对差 12 类，含 CI 与 BH q），摘要、3.2、3.3、4、5 全部标注两种分母的数值，局限新增「两种分母不可互换」 | §2.1 L47，§3.2 L87/89/91，§3.3 L95/97，Table 2B 与 Table 3B，§4 第 1/2/7 段，§5，Limitations |
| P0-3 | 行业致死层估计被过度解读（行业 FAT 单元格计数中位 1 至 13.5 起，多格 0% 或 100%），行业层 q<0.05 不应作稳健证据 | 方法 2.3 决策规则补写「行业层 FAT 小计数，sector q 值只描述不作稳健证据」，3.6 增补小计数说明并把 highest 改为 largest，P4/P5 段尾补同义 caveat，§4 删除 `deserve priority in prevention and in inspection targeting ...` 与行业优先表述，改为 describe which types of harm are over-represented，§4 行业段增补「No formal sector comparison or ranking was performed」，摘要与结论改为 rested on small counts | §2.3，§3.6，§4 第 1/3/5 段，摘要，§5，Limitations |
| P0-4 | 时间比较受 2014 年五国断序列旗标与 2024 年缺英国混淆：主趋势须剔除断旗标国家，或把共同面板作为主分析 | 主趋势样本改为「2014 无断序列旗标且两年均在主样本」（D_GE4 n=23，FAT n=17），无限定共同面板（27/19）作敏感性保留在 Table 4，新增 Table 4B（主趋势样本 12 类配对变化，含 CI 与 BH q，并列出 TOTAL 分母三项），§3.4 整段重写，§4 趋势段重写并明写「no temporal trend is claimed」，§5 与 Limitations 同步 | §2.2，§2.3 S3，§2.4，§3.4，Table 4B，§4 第 4 段，§5，Limitations |
| P1-1 | 摘要与讨论夸大行业可复现性（`pattern held across 11 sectors` 与事实不符） | 摘要改为「the wound difference was negative in all 11 sectors and the multiple-injury difference positive in seven (q < 0.05)，2014 differences had the same direction」，§4 第 1 段改为「INJ010 negative in all 11, INJ120 positive with q<0.05 in seven; sector estimates rest on small fatal counts and are not interpreted as confirmatory evidence」 | 摘要，§4 第 1 段 |
| P1-2 | 行业排序断言（如 manufacturing had the highest wound share）缺不确定性或正式比较 | 摘要删除行业排序句，§3.6 把 highest 改 largest，§4 行业段改为列举数值并写明「No formal sector comparison or ranking was performed, and sector medians carry no interval for between-sector differences」，Limitations 同步 | 摘要，§3.6，§4 第 3 段，Limitations |
| P1-3 | 未把伤害类型与过程安全变量连接 | §4 增补：ESAW 事件变量（deviation、contact mode、working environment）与化学/过程安全暴露变量未纳入分析，衔接需相应数据表，留待后续 | §4 第 2 段末，§4 第 5 段末 |
| P1-4 | q>0.05 的未调整时间变化仍被讨论为可能变化 | §4 趋势段删除「may have shifted within severe types rather than changed overall」及伴随解释，改为全部描述性、不主张时间趋势，§3.4 明写所有变化只描述（含 D_GE4 INJ010 的 bootstrap 区间不含 0 但 BH q=0.2064 不是显著变化） | §3.4，§4 第 4 段 |
| P1-5 | 缺失与报告质量只做阈值处理，未建模 | §4 报告完整度段与 Limitations 增补：报告质量只经 20% 主阈值与 10%/5% 敏感性阈值处理，未建模，阈值以下报告差异与编码差异所致残余偏倚不能排除 | §4 第 6 段，Limitations |
| P2-1 | 把 EU27 汇总与平表对照升为主结果 | v0.2 未改主表结构，EU27 对照已在 §3.8 与 §4 报告完整度段给出（EU27 同分母 2024 D_GE4 INJ010 30.71% vs 国家中位 41.81%），在中文投稿稿排版时再决定是否前置 | §3.8，§4 第 6 段 |
| P2-2 | 补就业或暴露分母，或说明为何不能估计发生率 | §2.1/§4/§5 已写明无雇工分母、只描述构成，Limitations 保留，不新增发生率 | §2.1，Limitations |
| P2-3 | 说明多处损伤的编码与国家差异 | Limitations 保留「'multiple injuries' 可能跨国编码不同」（Molinero-Ruiz 2015），v0.2 未改 | Limitations |
| P2-4 | 收敛 3 条 PSEP 本刊自引用法 | 目标刊已改中文刊，v0.2 英文工作稿保留 20 条文献不变，转投中文稿时按新刊要求替换为本刊自引（≥2 且 ≤3 条，选刊已定后检索核验） | `目标刊推荐.md` 第一节与第三节 |

## 二、本轮额外修正（数据一致性）

- v0.1 §3.6 写「the number of countries with fewer than 10 fatal accidents in the section ranged from 8/18 in F to 13/13 in I」。经 `results_stage2.json` 的 `industry_FAT["2024"]` 复算：lt10 最小为 F 8/18，最大为 O 14/15（I 13/13、C 13/20、N 13/16 并列其次）。v0.2 改为「from 8/18 in F to 14/15 in O」，§4 行业段同步改为「8 of 18 to 14 of 15 countries」，Limitations 改为「up to 14 of 15 countries」。该修正只改事实错值，不改任何其他结果。
- 摘要字数：v0.1 为 200 词，v0.2 为 199 词（`check_numbers_v02.py` 实测），仍 ≤200。

## 三、未改动范围

- `Manuscript_draft_v0.1.md`、阶段 1 与阶段 2 全部文件（面板、分析脚本、结果、断言）未改。
- 表 1 至表 8 的数值行、图 1 至图 5 源数据与图注文件（Figure 2 与 Figure 3 图注只在括注中指向新表）、20 条文献与引用关系、作者块与声明留空未改。
- 未改投稿台账、`_ops/submission-locks.json`、公开仓库（v0.1 尚未建仓库）。

## 四、待后续轮次

- 门 B 复评 v0.2（deepseek-v4-pro 主审 + 不同厂商二厂商），确认 P0/P1 已全部回应。
- STROBE 清单 v0.2（按 v0.2 更新摘要、方法、结果与补充表）。
- 公开仓库同步 v0.2（v0.1 尚未建公开仓库，本候选首次建库时直接按 v0.2 内容建立）。
- 按首选《中国安全生产科学技术》要求写中文投稿稿（压缩版面、中英文摘要、本刊自引检索核验）。
- 门 A 逐页目检、门 C 机械检查、投稿前复核在投锁与投稿。
