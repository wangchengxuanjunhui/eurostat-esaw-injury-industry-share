# 修订说明 v0.3 · round-012 候选 1（Eurostat ESAW 行业×伤害类型 hsw_n2_07）

> 日期：2026-12-25 ｜ 新稿：`Manuscript_draft_v0.3.md`（98,111 字符，645 行，8 张主表加 Table 2B、3B、4B，5 条图注，20 条文献，摘要 196 词）
> 保留原样：`Manuscript_draft_v0.2.md`（96,009 字符，643 行）｜ 修订生成脚本：`make_v03.py`（12 处唯一命中替换，0 失败，日志 `make_v03_check.json`）
> 回应对象：`对抗自审_v02.md`（门 B 复评，主审 deepseek-v4-pro 判 Minor revision，二厂商 glm-4-flash 判 Accept）

## 一、逐条回应

| 门 B 项 | 主审意见要点 | v0.3 处理 | 落点 |
|---|---|---|---|
| P1-new-1 | 摘要 multiple-injury difference positive in seven (q < 0.05) 未立即标注名义或描述性 | 摘要改为 positive in seven (nominal q < 0.05; descriptive)，末句缩短以保持摘要 196 词。§4 首段与 §3.6 的 P5 段同步把 q < 0.05 改为 nominal q < 0.05 并保留小计数描述性说明 | 摘要 L15，§3.6 L123，§4 L149 |
| P1-new-2 | §3.5 对行业 D_GE4 中位数使用 highest 与 lowest，属排序式表述 | §3.5 第一段改为 observed country-median share was largest / smallest，第二段 INJ060 与 INJ050 改为 had the largest observed country medians，并补写 these extremes are descriptive observations, and no formal between-section comparison was performed 与 no formal between-section comparison or ranking was performed。Table 5 注 highest country median 改 largest country median | §3.5 L109、L111，Table 5 注 L514 |
| P2-new-1 | 讨论缺中国相关性与普适性段落 | §4 安全工程用途段后新增一段：ESAW 与中国工伤统计的法规、分类与报告口径不同，hsw_n2_07 式行业乘伤害类型交叉表未在本研究检索到，故份额不可外推为中国估计。可迁移的是程序性做法，包括明示分母、报告未指明份额、分离真零与非报告，以及在同一报告单元内做严重度对比，落地前需完成分类映射与分母对齐 | §4 新增段 L161 |
| P2-1（旧，Partially） | EU27 官方基准仍只在敏感性行 S11 | §3.8 EU27 段末新增定位说明：EU27_2020 为报告国人口加权汇总，不是国家级观测，也不是国家级设计分析单元，故以同分母外部基准保留在 Table 8 S11。Table 8 注同步加一句同义说明 | §3.8 L143，Table 8 注 L627 |
| P2-4（旧，Partially） | 3 条 PSEP 本刊自引尚未替换 | 目标刊已改为《中国安全生产科学技术》，英文工作稿保留 20 条文献不变。中文投稿稿阶段按新刊检索并核验 2 至 3 条本刊自引替换 | `目标刊推荐.md`，待中文投稿稿阶段 |

## 二、未改动范围

- `Manuscript_draft_v0.2.md` 与 `Manuscript_draft_v0.1.md`、阶段 1 与阶段 2 全部文件未改。
- 表 1 至表 8 与 Table 2B、3B、4B 的数值行未改，图件源数据与图注未改，20 条文献与引用关系未改，作者块与声明留空未改，STROBE 清单、公开仓库、投稿台账与投稿锁未改。
- 本轮只改表述、标注与定位，并新增不含新数字的中国适用性段。`check_numbers_v03.py` 继承 v0.2 全部数字与引文断言并新增 v0.3 断言，FAILS 0。

## 三、下一步

- STROBE 清单 v0.3。
- 公开仓库首建（按 v0.3）。
- 按《中国安全生产科学技术》写中文投稿稿并检索核验 2 至 3 条本刊自引。
- 排版、门 A 逐页目检、门 C、投稿前复核在投锁与投稿。
