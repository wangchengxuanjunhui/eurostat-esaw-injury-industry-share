# 门禁核验 · 中文投稿稿 v1（round-012 候选 1，拟投《中国安全生产科学技术》）

> 日期：2026-12-25 ｜ 文件：`阶段3-Eurostat伤害类型行业/Manuscript_zh_v1.md`（326 行，31,817 字符，非空白 28,584 字符）｜ 依据英文工作稿 `Manuscript_draft_v0.3.md` 与阶段 2 `results_stage2.json`、`results_v02_addendum.json` 压缩改写

## 一、格式核对（对照《中国安全生产科学技术》投稿须知）

- 题名：`欧洲21个行业职业事故伤害类型构成及严重度差异分析`，汉字 23 个（不超过 25 个），中英文含义一致。
- 中文摘要：含【目的】【方法】【结果】【结论】四要素。英文摘要：含 Purpose、Methods、Results、Conclusions 四要素。
- 关键词：中文 5 个（职业事故，伤害类型，严重度，欧洲工作事故统计，行业构成），英文 5 个（Occupational accidents; Injury type; Severity; Eurostat ESAW; Industry composition），均在 4 至 6 个范围。
- 主表 5 个：表1 样本流与报告完整度，表2 2024 年国家主样本 12 类伤害类型构成中位份额，表3 同国同年 FAT 减 D_GE4 配对差，表4 2014 至 2024 年主趋势样本配对变化，表5 2024 年行业层构成与配对差（Panel A 21 行业首位类型，Panel B 11 行业 INJ010 与 INJ120 配对差）。表题中英文对照，三线表结构。
- 主图 3 个：图1 2024 与 2014 年国家主样本 12 类伤害类型构成（原英文稿 Figure 2），图2 同国同年配对差（原 Figure 3），图3 行业层 D_GE4 构成与首位类型（原 Figure 4）。图注中英文对照。
- 其余图表入补充材料：补充表 S1 至 S8、补充图 S1（原 Figure 5 行业层 FAT 构成与配对差）与补充图 S2（原 Figure 1 样本流与报告完整度），文内已逐处引用 S1 至 S7 与补充图 S1。
- 作者信息：王呈瑄，中国矿业大学安全工程学院，江苏徐州 221116，E-mail 16263597@cumt.edu.cn，ORCID 0009-0002-9609-2968。中图分类号 X928，文献标志码 A。利益冲突、基金（无）、数据可用性、作者贡献、AI 使用、伦理与 STROBE 声明齐备，无占位符。

## 二、编号与引文核对

- 参考文献 23 条，GB/T 7714 顺序编码制，按正文首次出现顺序编号 1 至 23（`check_numbers_zh_v1.py` 抽取正文引文标记，首次出现序列 `[1, 2, ..., 23]` 严格递增），正文引用与文后条目一一对应，无漏引与多余条目。
- 本刊自引 3 条（均在引言首次出现，[5] 张玉等 2025 21(S2): 176-181，[6] 赵军等 2025 21(1): 153-160，[7] 周敏琪等 2025 21(S1): 200-208），满足全局规则 20 的 2 至 3 条上限，经上轮 `reference_verify` 3 VERIFIED。其余 20 条为英文工作稿已核验文献，[1] 至 [4] 与 [8] 至 [23] 对应注册库核验记录见 `References_verified.md`。
- 英文工作稿中 PSEP 自引（Attwood、Fu、Wang）在新目标刊文本中不再作为本刊自引，仅作为主题文献保留（[20]、[21]、[22]）。全文无 PSEP 目标刊残留。

## 三、数字与结构校验

- `check_numbers_zh_v1.py` 运行结果：PASS，failures 0。校验内容：
  - 题名汉字 23（≤25），中英文摘要四要素齐备，中文关键词 5、英文关键词 5，章节标题齐备，主表 1 至 5 与主图 1 至 3 题注齐备，无占位符。
  - 表1 Panel A 与 Panel B 逐行由 `results_stage2.json` 的 `sample_flow` 重建比对，8 行全部命中。
  - 表2 的 12 类（2024 D_GE4 与 FAT 主分母 s12 及 TOTAL 分母）逐格由 `results_stage2.json` 的 `composition_2024` 与 `results_v02_addendum.json` 的 `composition_by_denominator` 重建比对，12 行全部命中。
  - 表3 的 12 类（2024 与 2014 中位差、CI、正负平计数、Wilcoxon p、BH q）逐格由 `paired_fat_minus_ge4` 重建比对，12 行全部命中。
  - 表4 的 12 类（D_GE4 n=23 与 FAT n=17 受限趋势样本中位变化、CI、升降平计数、BH q）逐格由 `results_v02_addendum.json` 的 `trend_restricted_bflag` 重建比对，12 行全部命中。
  - 表5 Panel A 的 21 个 NACE 行业首位与次位类型、中位份额、差距与并列标志，Panel B 的 11 个行业 INJ010 与 INJ120 配对差、CI、正负计数与 `q_industry_bh`（11 行业家族）逐格由 `industry_D_GE4` 与 `industry_paired_fat_minus_ge4_2024` 重建比对，全部命中。
  - 正文关键数字（2024 与 2014 构成、配对差、变化、行业极值、离散度、Wilson 区间、敏感性、EU27 基准等 90 余项）全部命中，引文首次出现顺序与 23 条文献全引用均通过。

## 四、门禁结果

- `writing_check.py`：通过（28,584 非空白字符，引号 1，破折号 0，分号 0，省略号 0，AI 腔词无）。日志 `writing_check_zh_v1.txt`。
- `gate_text.py`（submission-gate 门 C）：FAIL 0 / WARN 0，可交付（口径清单需人眼核对：bootstrap 种子 20261225、样本量 28/20/25/23/17、阈值与计数门槛等，已由 `check_numbers_zh_v1.py` 逐项复核）。日志 `gate_text_zh_v1.txt`。
- `writing-gate.py`：PASS，AI 率 51.3（low），防御性命中 1（非阻断），AI 腔命中 0，无阻断无警告。日志 `_writing_gate_zh_v1.txt`。
- `paper_quality_gate.py`（阶段 3 目录）：创新性 40/40，学术性 30/30，论文质量 30/30，总分 100/100，结论 PASS。日志 `_paper_quality_gate_zh_v1.txt`。

## 五、未完成事项与下一步

- 尚未生成：补充表 S1 至 S8 的实际文件（当前中文稿仅列清单与文内引用，数据已在阶段 2 与阶段 3 的结果文件中具备），补充图 S1 与 S2 的图注与文件映射。
- 尚未更新：STROBE 清单尚无中文稿版本（现有 STROBE_checklist_v0.3.md 对应英文 v0.3），投稿前须按中文稿章节与行号生成中文版 STROBE 清单。
- 尚未排版：按《中国安全生产科学技术》双栏 A4 8 至 9 页（五号字，中文宋体，英文 Times New Roman，图表中英对照、三线表）生成 DOCX/PDF 后，进行门 A 逐页目检、门 C 复核、公开仓库同步中文稿与补充材料、在投锁复核并投稿。
- 本轮未改 Manuscript_draft_v0.3.md 及更早英文原稿、表 1 至表 8 与 Table 2B、3B、4B 数值、图件源文件、阶段 1 与阶段 2 原数据与原结果、文献核验记录、STROBE 清单、公开仓库、投稿台账与投稿锁，未推飞书。
