# 门禁核验记录 · 阶段3-Eurostat伤害类型行业 Manuscript_draft_v0.1

> 日期：2026-12-25 ｜ 对象：`Manuscript_draft_v0.1.md`（82,982 字符，586 行。8 表、5 图注、20 条文献含 3 条 PSEP 本刊自引。摘要 200 词。关键词 6 个）
> 性质：阶段 3 初稿 v0.1 中间门禁。尚未投稿，未改阶段 1 与阶段 2 数据与结果，未推飞书、未动投稿台账与投稿锁。

## 一、已通过项

| 门禁 | 命令 / 工具 | 结果 |
|---|---|---|
| 中文字数规范 | `_ops/scripts/writing_check.py Manuscript_draft_v0.1.md` | 通过：引号 0、破折号 0、分号 0、省略号 0、AI 腔词无（日志 `writing_check_v0.1.txt`） |
| 机械检查（门 C 初检） | `submission-gate/scripts/gate_text.py Manuscript_draft_v0.1.md` | 可交付：FAIL 0 / WARN 0。口径清单 40 条供人眼核对（日志 `gate_text_v0.1.txt`） |
| 写作门禁 | `writing-gate/writing-gate.py Manuscript_draft_v0.1.md` | PASS：AI 率 57.0（low），防御性命中 1（非阻断），AI 腔命中 0，无阻断项、无警告项（日志 `_writing_gate_v0.1.txt`） |
| 数字对账 | `check_numbers_v01.py` | FAILS 0。`abstract_words=200 references=20 psep_self_citations=3`。表 1 至表 7 逐行由 `results_stage2.json` 独立重算核对，表 8 与正文关键值核对 |
| 图件核验 | `figures/verify_figures.py` | 164 项检查 0 失败。5 组 PNG（300 dpi）与 TIFF（600 dpi，LZW 压缩）、5 个源数据 CSV。5 张 PNG 已逐张目检，首轮图 1 图例压点、图 2 数值标签与误差棒重叠、图 5 图例压点已修正并复看 |
| 文献核验 | `reference_verify`（20 条）＋ `paper_cite`/Crossref | 19 VERIFIED、0 CHECK、1 NOT FOUND（Eurostat Statistics Explained 官方页，索引库不收录，站点停服未重取原文）。PSEP 本刊自引 3 条（Attwood 2006、Fu 2020、Wang 2022）VERIFIED，满足 2–3 条 |
| 创新性评估 | `创新性评估.md` | 四要素齐备（研究空白、贡献一句话、最接近 3 篇、最笨合理基准对照）。实质自评 31/40 |

## 二、阶段 3 质量门禁（中间状态）

- `python _ops/scripts/paper_quality_gate.py 论文流水线/阶段3-Eurostat伤害类型行业`：
  - 创新性 40/40。学术性 30/30。论文质量 22/30。总分 92/100。结论 FAIL（暂缓投稿）。
  - 唯一 FAIL：缺门 B 对抗审稿报告（下一轮执行）。
  - 报告落盘 `Quality_gate_report.md`。
- 按 `质量标准.md` 与 `00_运行手册.md`，该 FAIL 在 v0.1 阶段属预期中间状态。未达到 PASS 前不投稿、不降格改投。下一轮按计划执行门 B 对抗自审（`deepseek-v4-pro` 主审 + 不同厂商二厂商），目标把质量门禁提到 100/100，再做 STROBE 清单、公开仓库同步、PSEP 排版、门 A 逐页目检、门 C 机械检查与投稿前复核。

## 三、门 B 完成后复跑（2026-12-25 20:35）

- 门 B 对抗自审 v0.1 完成：`对抗自审_v01.md`（deepseek-v4-pro 主审判 Reject，理由集中在 PSEP 期刊范围，二厂商 zhipu glm-4-flash 判 Major revision）。`python _ops/scripts/paper_quality_gate.py 论文流水线/阶段3-Eurostat伤害类型行业` 复跑 PASS：创新性 40/40、学术性 30/30、论文质量 30/30、总分 100/100，原唯一 FAIL 消除，`Quality_gate_report.md` 已更新。
- 门 B 判 Reject 的原因是 PSEP 范围而非数据与设计，按 `质量标准.md` 门 B 未过不投稿。下一轮出 v0.2 正面回应主审 P0 四项与 P1 五项，并重估目标刊。

## 四、其他说明

- 本轮只新建 `阶段3-Eurostat伤害类型行业/`（稿件、创新性评估、目标刊推荐、References_verified、Numbers_traceability、check_numbers_v01.py、门禁核验_v0.1.md、Quality_gate_report.md 与 figures/）与 `_src/round012_injury_industry/build_manuscript_v01.py`。未修改阶段 1 与阶段 2 任何文件，未改在投稿件、投稿台账、`_ops/submission-locks.json`，未推飞书。
- 目标刊 PSEP 的 Guide for Authors 已于 2026-12-25 读取（摘要 ≤200 词、关键词 1–6 个、single anonymized review、无行号、作者-年制参考文献、GenAI 声明置文献表前、竞争利益声明走 Elsevier declarations tool。未见 Highlights 强制要求），详见 `目标刊推荐.md`。
- 稿件 Figure 1 至 Figure 5 图注与 `figures/figure_captions.md` 一致。PSEP 要求图件单独提交，300 dpi 以上，当前 PNG 为 300 dpi、TIFF 为 600 dpi，投稿前再按 PSEP 图件规格复核。
- 状态：阶段 3 初稿 v0.1 完成。下一步：门 B 对抗自审 v0.1（二厂商）→ 按意见修订 v0.2 → STROBE 清单 → 公开仓库 → PSEP 排版 → 门 A → 门 C → 投稿前复核与投稿。
