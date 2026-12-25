# Repository documents: Chinese submission package v1

This index maps the files of the Chinese submission package v1 (manuscript for 《中国安全生产科学技术》, Journal of Safety Science and Technology) to the manuscript sections they support and to the original working file names in the project directory. The Chinese manuscript `manuscript/Manuscript_zh_v1.md` reports the same underlying numbers as the English working draft v0.3 and uses the 12-classified-type sum (`s12`) and the official reported total (TOTAL) as co-primary denominators, consistent with v0.3.

| Package item | File in this repository | Original working file | Content | Manuscript section(s) |
|---|---|---|---|---|
| Chinese manuscript v1 | `manuscript/Manuscript_zh_v1.md` | `Manuscript_zh_v1.md` | Chinese submission manuscript (326 lines, 31,817 characters), Tables 1 to 5, Figures 1 to 3, 23 references | All sections |
| Journal layout | `manuscript/Manuscript_zh_v1_journal_layout.docx`, `.pdf` | `Manuscript_zh_v1_期刊排版.docx`, `.pdf` | A4 nine-page journal layout (single column front matter, two column main text, three-line tables, bilingual captions) | Submission version |
| STROBE checklist | `docs/STROBE_checklist_zh_v1.md` | `STROBE_checklist_zh_v1.md` | Chinese STROBE checklist (34 sub-items; 33 reported, 1 not applicable) | Reporting guideline statement |
| Gate verification record | `docs/gate_checks_zh_v1.md` | `门禁核验_zh_v1.md` | Writing check, mechanical check, writing gate and paper quality gate for the Chinese manuscript v1 | Reporting checks |
| Gate A page review | `docs/gate_A_page_review_zh_v1.md` | `门A_逐页目检记录_zh_v1.md` | Page-by-page visual inspection of the nine rendered pages | Submission checks |
| Gate C mechanical check | `docs/gate_C_mechanical_check_zh_v1.md` | `门C_机械检查记录_zh_v1.md` | DOCX and PDF text-layer number reconciliation and residual marker scan | Submission checks |
| Layout verification | `docs/layout_verification_zh_v1.md` | `排版核验_zh_v1.md` | Layout build and verification record (80 assertions, 0 failures) | Submission formatting |
| Supplementary generation record | `docs/supplementary_generation_record_zh_v1.md` | `补充材料生成记录_zh_v1.md` | Generation and verification record of Supplementary Tables S1 to S8 and Figures S1 and S2 | Supplementary materials |
| STROBE verification record | `docs/STROBE_zh_v1_verification_record.md` | `STROBE清单_zh_v1_核验记录.md` | Independent verification of the Chinese STROBE checklist (492 checks, 0 failures) | Reporting guideline statement |
| Self-citation search record | `docs/self_citation_search_and_verification.md` | `本刊自引检索与核验_v0.3.md` | Search of the target journal website via CNKI and verification of three journal self-citations | References |
| Supplementary tables and figures | `supplementary/` | `补充材料/` | Supplementary Tables S1 to S8, Supplementary Figures S1 and S2 (PNG), captions and list | Supplementary materials list |
| Chinese-journal figures | `figures_zh_journal/` | `figures_zh_journal/` | Figures 1 to 3 of the Chinese manuscript (PNG) and source CSVs | Figures 1 to 3 |
| Verification scripts | `code/check_numbers_zh_v1.py`, `code/verify_strobe_zh_v1.py`, `code/verify_supplementary_zh_v1.py`, `code/verify_zh_layout_v1.py` | same names | Assertions on numbers and citations, STROBE checklist, supplementary tables and journal layout | All sections |
| Build scripts | `code/build_supplementary_zh_v1.py`, `code/make_figures_zh_journal.py`, `code/build_zh_journal_docx_v1.py` | same names | Builders of the supplementary tables, the three Chinese-journal figures and the journal layout | Submission package |
| Verification outputs | `results/verify_strobe_zh_v1.json`, `results/verify_supplementary_zh_v1.json`, `results/verify_zh_layout_v1.json`, `results/build_supplementary_zh_v1_check.json`, `results/build_zh_journal_docx_v1_check.json`, `results/check_numbers_zh_v1_output.txt`, `results/gateC_zh_v1_result.json` | same names | Recorded outputs of the checks | All sections |
| Reported-total unrestricted panel | `results/results_supp_s4_unrestricted_total.json` | same name | Reported-total denominator for the unrestricted common panel (Supplementary Table S4) | Supplementary Table S4 |

## Notes

- Supplementary Table and Figure file names under `supplementary/` follow the Chinese names listed in `supplementary/补充材料清单.md` and in the manuscript supplementary materials list.
- The supplementary TIFF files in the project submission package are byte-identical copies of `figures/Figure5_sector_FAT_and_paired.tif` and `figures/Figure1_sample_flow.tif`; the repository stores the PNG versions under `supplementary/`.
- The three source CSVs under `figures_zh_journal/` are row-by-row identical to `figures/Figure2_source.csv`, `figures/Figure3_source.csv` and `figures/Figure4_source.csv`; no numbers were recomputed for the Chinese-journal figures.
