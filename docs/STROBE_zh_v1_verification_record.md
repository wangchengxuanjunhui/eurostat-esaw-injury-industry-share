# STROBE 清单中文版生成与核验记录（round-012 候选 1，中文投稿稿 v1）

> 日期：2026-12-25 ｜ 稿件：`Manuscript_zh_v1.md`（326 行，31,817 字符，非空白 28,584 字符，51,495 字节，SHA-256 f076999413087b0eafdca07e77a050d4cbca1d5ec8131db30a9540bd3011add3）｜ 清单：`STROBE_checklist_zh_v1.md`（16,101 字符，29,807 字节）｜ 校验：`verify_strobe_zh_v1.py`（492 项断言，0 失败，输出 `verify_strobe_zh_v1.json`）

## 一、产出清单

- 新建 `STROBE_checklist_zh_v1.md`，按 STROBE 观察性研究合并清单 22 个编号项展开 34 个子项（1a 1b 2 3 4 5 6a 6b 7 8 9 10 11 12a 12b 12c 12d 12e 13a 13b 13c 14a 14b 14c 15 16a 16b 16c 17 18 19 20 21 22），逐项映射到 `Manuscript_zh_v1.md` 的章节、行号、表注、图注、声明与补充材料清单。
- 状态统计：Reported 33、Partial 0、Pending 0、N/A 1（6b 非配对设计）。第 22 项（资金与声明）由英文 v0.3 清单的 Pending 转为 Reported，中文投稿稿作者块与 7 项声明（利益冲突、基金、数据可用性、作者贡献、AI 使用、伦理、报告规范）全部填写。
- 清单含「与英文工作稿 v0.3 清单的口径差异」与「后续步骤」两节，交代主表由 11 个压缩为 5 个（表1 至表5，表5 含 Panel A 与 Panel B）、主图注由 5 条压缩为 3 条（图1 至图3）、文献由 20 条扩为 23 条（含 3 条《中国安全生产科学技术》本刊自引）、TOTAL 分母并入表2 至表4、其余移入补充表 S1 至 S8 与补充图 S1 至 S2，数值口径与英文稿 v0.3 一致。
- 新建 `verify_strobe_zh_v1.py`：独立核对稿件行数与字符数与字节数与 SHA-256、章节与表题与表注与图注锚点、中英文摘要四要素与中文摘要 840 字与英文摘要 364 词、中英文关键词各 5 个、23 条文献序号与 3 条本刊自引、补充材料清单 10 项、清单 34 行编号与 33 Reported 与 1 N/A、每行行号锚点范围与逐项锚点文本、禁用标点。运行结果 checks=492 failures=0，JSON 输出 `verify_strobe_zh_v1.json`。

## 二、稿件摘要笔误修正

- `verify_strobe_zh_v1.py` 核对中发现 `Manuscript_zh_v1.md` 第 15 行中文摘要一处笔误：「主趋势样本13类伤害类型」应为「主趋势样本12类伤害类型」（全文伤害类型为 12 个已分类类别，英文摘要为 no injury type changed significantly，无 13 类之说）。
- 修正方式：仅替换该 1 处（13 改为 12），行数 326、字符 31,817、非空白 28,584、字节 51,495 均不变，新 SHA-256 f076999413087b0eafdca07e77a050d4cbca1d5ec8131db30a9540bd3011add3。全文复查 `13类` 与 `13 类` 0 命中。
- `check_numbers_zh_v1.py` 新增 2 项断言（中文摘要须含「主趋势样本12类伤害类型」、全文不得含「13类」），复跑 failures 0，输出 `check_numbers_zh_v1_output.txt`。
- 复跑稿件门禁并更新日志：`writing_check_zh_v1.txt` 通过（28,584 字，引号 1，破折号 0，分号 0，省略号 0，AI 腔词无），`gate_text_zh_v1.txt` FAIL 0 / WARN 0，`_writing_gate_zh_v1.txt` PASS（AI 率 51.3 low，防御性命中 1 非阻断，AI 腔 0），`_paper_quality_gate_zh_v1.txt` PASS（创新性 40/40，学术性 30/30，论文质量 30/30，总分 100/100）。
- `门禁核验_zh_v1.md` 三处数字与当前日志对齐（28,582 改为 28,584，引号 0 改为引号 1，AI 率 51.4 改为 51.3）。

## 三、清单门禁

- `writing_check.py`：通过（13,936 字，引号 0，破折号 0，分号 0，省略号 0，AI 腔词无），日志 `writing_check_strobe_zh_v1.txt`。
- `gate_text.py`（submission-gate 门 C）：FAIL 0 / WARN 0，可交付，日志 `gate_text_strobe_zh_v1.txt`。
- `writing-gate.py`：PASS，AI 率 45.5（low），防御性命中 3（非阻断），AI 腔命中 0，无阻断无警告，日志 `_writing_gate_strobe_zh_v1.txt`。
- `verify_strobe_zh_v1.py`：checks=492 failures=0，日志 `verify_strobe_zh_v1_out.txt` 与 `verify_strobe_zh_v1.json`。

## 四、未改文件

- 除上述第 15 行摘要 1 处笔误修正外，未改 `Manuscript_zh_v1.md` 其余内容与数值，未改英文稿 v0.3 及更早版本、表1 至表5 数值与图件源文件、阶段 1 与阶段 2 原数据与原结果、文献表与文献核验记录、补充材料目录 `补充材料/`（补充表 S1 至 S8 与补充图 S1 至 S2 与清单 10 个 Markdown 与 4 个图像文件）、公开仓库、投稿台账与投稿锁，未推飞书。

## 五、下一步

- 按《中国安全生产科学技术》投稿须知完成双栏 A4 8 至 9 页排版（五号字，中文宋体，英文 Times New Roman，图表中英文对照，三线表样式），随后门 A 逐页目检、门 C 复核、公开仓库同步中文稿与补充材料（含本 STROBE 中文清单）、复核在投锁并投稿。
