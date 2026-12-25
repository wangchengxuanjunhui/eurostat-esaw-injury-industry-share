# 门禁核验记录 · 阶段3-Eurostat伤害类型行业 Manuscript_draft_v0.2

> 日期：2026-12-25 ｜ 对象：`Manuscript_draft_v0.2.md`（96,009 字符，643 行，8 张主表加 Table 2B、3B、4B，5 条图注，20 条文献，摘要 199 词）
> 性质：阶段 3 门 B 后修订稿中间门禁。未投稿，未改阶段 1 与阶段 2 数据与结果，未推飞书、未动投稿台账与投稿锁。

## 一、本轮门禁结果

| 门禁 | 命令 / 工具 | 结果 | 日志 |
|---|---|---|---|
| 中文字数规范 | `_ops/scripts/writing_check.py Manuscript_draft_v0.2.md` | 通过：字数 78,686，引号 0，破折号 0，分号 0，省略号 0，AI 腔词无 | `writing_check_v0.2.txt` |
| 机械检查（门 C 初检） | `submission-gate/scripts/gate_text.py Manuscript_draft_v0.2.md` | 可交付（WARN 需人工判）：FAIL 0 / WARN 0 | `gate_text_v0.2.txt` |
| 写作门禁 | `writing-gate/writing-gate.py Manuscript_draft_v0.2.md` | PASS：AI 率 58.3（low），无阻断项、无警告项 | `_writing_gate_v0.2.txt` |
| 数字对账 | `check_numbers_v02.py` | FAILS 0。`abstract_words=199 references=20 psep_self_citations=3`。表 1 至表 8 与 v0.1 同（从 `results_stage2.json` 独立重算），表 2B、3B、4B 从 `results_v02_addendum.json` 独立重算，v0.2 新增正文数字与被撤下的 v0.1 表述均逐项断言 | `check_numbers_v02_output.txt` |
| 补充计算 | `addendum_v02.py` → `results_v02_addendum.json` | 91 项断言 0 失败：s12 中位与 `composition_2024/2014` 逐类一致，TOTAL 中位（KEY5）与 `sensitivity.denominator.composition_key_medians` 逐项一致，TOTAL 配对差（KEY3）与 `paired_key` 一致，限制趋势样本 n 与中位和 `b_flag_2014_exclusion` 一致 | `results_v02_addendum.json` |
| 质量门禁 | `python _ops/scripts/paper_quality_gate.py 论文流水线/阶段3-Eurostat伤害类型行业` | PASS：创新性 40/40、学术性 30/30、论文质量 30/30、总分 100/100，无 FAIL | `_paper_quality_gate_v0.2.txt`、`Quality_gate_report.md` |

## 二、口径清单（人眼核对项，2026-12-25 20:46）

- 主样本：2014 D_GE4 n = 28、FAT n = 25，2024 D_GE4 n = 28、FAT n = 20。
- 同国同年配对：2024 n = 20、2014 n = 25。s12 分母下 2024 年 P1/P2/P3 = +44.75、+19.96、−38.73 个百分点，TOTAL 分母下 = +38.76、+18.36、−38.51，2014 年 s12 下 = +38.34、+24.70、−38.05，TOTAL 下 = +24.27、+21.39、−32.60。
- 主趋势样本（剔除 2014 断序列旗标且两年主样本）：D_GE4 n = 23、FAT n = 17，D_GE4 INJ010 +2.65（BH q = 0.2064）、INJ050 −0.29（q = 0.3210）、INJ120 +0.13（q = 0.5355），FAT INJ120 +6.48（q = 0.1636）、INJ050 −3.35（q = 0.4826）、INJ010 +1.17（q = 0.1636）。无限定共同面板：D_GE4 n = 27、FAT n = 19。
- TOTAL 分母国家主样本中位（2024）：D_GE4 INJ010 39.93%、INJ030 24.55%、INJ020 17.47%、INJ050 2.80%、INJ120 1.38%，FAT INJ120 41.25%、INJ050 22.59%、INJ020 5.49%、INJ080 4.19%、INJ010 3.15%。2014 D_GE4 前三 40.02/24.42/15.12，2014 FAT 前三 24.69/23.93/5.56。
- 行业层：2024 D_GE4 21 个行业中 INJ010 首位 16 个、INJ030 首位 5 个，并列 6 个（D、H、J、K、Q、S），2024 FAT 达标 11 个行业（A、B、C、E、F、G、H、I、M、N、O），P4 INJ010 11/11 为负，P5 INJ120 7 个行业 q < 0.05（A、C、E、F、G、H、N）。较正后的 lt10 范围：F 8/18 至 O 14/15（v0.1 误写 13/13 in I）。
- 未变口径：UNK/TOTAL ≤ 20% 主样本阈值，10% 与 5% 敏感性，FAT 计数 ≥20 与 ≥10 敏感性，2014 b 旗标五国 BE、EL、FR、NL、NO，2024 无旗标，UK 无 2024 行，IE 29 起全 UNK、LU 4 起全 OTH 为无效 FAT 国年。

## 三、下一步

- 门 B 复评 v0.2（deepseek-v4-pro 主审 + 不同厂商二厂商），STROBE 清单 v0.2，按《中国安全生产科学技术》写中文投稿稿并检索 2–3 条本刊自引，公开仓库首建，门 A 逐页目检，门 C，投稿前复核在投锁与投稿。
