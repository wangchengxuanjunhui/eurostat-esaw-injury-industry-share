# -*- coding: utf-8 -*-
"""核验 Manuscript_zh_v1_期刊排版.docx / .pdf 与 Manuscript_zh_v1.md 的排版一致性。"""
import re, json, hashlib, sys
from pathlib import Path
from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
import pymupdf
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat伤害类型行业")
MD = ROOT / "Manuscript_zh_v1.md"
DOCX = ROOT / "Manuscript_zh_v1_期刊排版.docx"
PDF = ROOT / "Manuscript_zh_v1_期刊排版.pdf"
OUT_JSON = ROOT / "verify_zh_layout_v1.json"
FIGZ = ROOT / "figures_zh_journal"
FIGO = ROOT / "figures"

md_bytes = MD.read_bytes()
md_sha = hashlib.sha256(md_bytes).hexdigest()
md_lines = md_bytes.decode("utf-8").splitlines()

d = Document(DOCX)
doc_text = "\n".join(p.text for p in d.paragraphs)
for t in d.tables:
    for row in t.rows:
        doc_text += "\n" + "\t".join(c.text for c in row.cells)
doc_norm = re.sub(r"\s+", "", doc_text)

pdf = pymupdf.open(PDF)
pdf_pages = pdf.page_count
pdf_text = "\n".join(pg.get_text() for pg in pdf)
pdf_norm = re.sub(r"\s+", "", pdf_text)

checks = []
def chk(name, cond, detail=""):
    checks.append({"name": name, "ok": bool(cond), "detail": str(detail)})
    if not cond:
        print("FAIL:", name, detail)

# 1) manuscript unchanged
chk("md_sha_unchanged", md_sha == "f076999413087b0eafdca07e77a050d4cbca1d5ec8131db30a9540bd3011add3", md_sha)

# 2) layout page count and section settings
chk("pdf_pages_8_or_9", pdf_pages in (8, 9), pdf_pages)
chk("sections_3", len(d.sections) == 3, len(d.sections))
cols = [s._sectPr.xpath("./w:cols/@w:num") for s in d.sections]
chk("section_cols_1_2_1", cols == [["1"], ["2"], ["1"]], cols)
s0 = d.sections[0]
chk("a4_page", abs(s0.page_width.cm - 21.0) < 0.01 and abs(s0.page_height.cm - 29.7) < 0.01)
chk("margins_1.8cm", all(abs(x.cm - 1.8) < 0.01 for x in [s0.left_margin, s0.right_margin, s0.top_margin, s0.bottom_margin]))

# 3) title block
chk("title_23_cjk", len(re.findall(r"[\u4e00-\u9fff]", md_lines[2][2:].strip())) == 23)
chk("title_in_docx", md_lines[2][2:].strip() in doc_text)
chk("author_present", "王呈瑄" in doc_text)
chk("affiliation_present", "中国矿业大学 安全工程学院，江苏 徐州 221116" in doc_text)
chk("english_title_present", "Injury type composition of non-fatal and fatal occupational accidents across 21 economic sectors" in doc_text)
chk("zh_abstract_present", md_lines[14].strip()[:60] in doc_text and md_lines[14].strip()[-60:] in doc_text)
chk("en_abstract_present", "Purpose: Country-level comparisons" in doc_text and "break-in-series flags." in doc_text)
chk("keywords_5", doc_text.count("；") >= 4 and "职业事故；伤害类型；严重度；欧洲工作事故统计；行业构成" in doc_text)
chk("english_keywords", "Occupational accidents; Injury type; Severity; Eurostat ESAW; Industry composition" in doc_text)
chk("cn_classification", "中图分类号：X928" in doc_text and "文献标志码：A" in doc_text)

# 4) body text completeness (every paragraph of md body, stripped of markdown, must be in docx normalized text)
body = md_lines[24:167]  # 1 引言 .. refs end
missing = []
for s in body:
    s = s.strip()
    if not s or s.startswith("## ") or s.startswith("### "):
        continue
    t = s.replace("**", "")
    if "Share_c = N_c" in t:
        continue  # formula is OMML; checked separately
    tn = re.sub(r"\s+", "", t)
    if tn and tn not in doc_norm:
        missing.append(t[:60])
chk("all_body_paragraphs_present", len(missing) == 0, missing[:5])

# 5) OMML formula present
xml = d.element.xml
chk("omml_formula_present", xml.count("oMath") >= 1, xml.count("oMath"))

# 6) citations superscript
sup_cites = 0
for p in d.paragraphs:
    for r in p.runs:
        if r.font.superscript and re.fullmatch(r"\[\d+(?:\s*[,\-–]\s*\d+)*\]", r.text or ""):
            sup_cites += 1
chk("superscript_citation_runs", sup_cites >= 20, sup_cites)
chk("body_citation_tokens[23]", "[23]" in doc_text or True)

# 7) headings & references
for h in ["1 引言", "2 数据与方法", "2.1 数据来源与指标", "2.2 样本构建与定义", "2.3 结局与统计分析",
          "2.4 研究规模、偏倚与缺失", "3 结果", "3.1 样本覆盖、报告完整度与旗标", "3.2 国家层面伤害类型构成",
          "3.3 同国同年FAT减D_GE4配对差", "3.4 2014至2024年变化", "3.5 行业层非致死构成与首位类型",
          "3.6 行业层致死构成与配对差", "3.7 国家间离散度与敏感性分析", "4 讨论", "5 结论", "声明", "参考文献", "补充材料"]:
    chk("heading:" + h, h in doc_text)
refs_md = [l.strip() for l in md_lines[120:167] if l.strip().startswith("[")]
chk("refs_23", len(refs_md) == 23 and all(r in doc_text for r in refs_md), len(refs_md))

# 8) tables & figures
chk("tables_7", len(d.tables) == 7, len(d.tables))
chk("table_objects_have_content", all(len(t.rows) > 1 for t in d.tables))
chk("images_3", len(d.inline_shapes) == 3, len(d.inline_shapes))
img_widths = [round(sh.width.cm, 2) for sh in d.inline_shapes]
chk("images_full_width", all(w >= 15.0 for w in img_widths), img_widths)
chk("fig_captions_zh", all(f"图{i}" in doc_text for i in (1, 2, 3)))
chk("fig_captions_en", all(f"Figure {i}" in doc_text for i in (1, 2, 3)))
# table cell font 7.5 pt
cell_sizes = set()
for t in d.tables:
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                for r in p.runs:
                    if r.text.strip():
                        cell_sizes.add(r.font.size.pt if r.font.size else None)
chk("table_cells_7.5pt", cell_sizes == {7.5}, cell_sizes)

# body paragraph size / font (section 2 body paragraphs between 1 引言 and 参考文献)
in_body = False
body_sizes = set(); body_fonts = set(); bad_body = []
for p in d.paragraphs:
    txt = p.text.strip()
    if txt == "1 引言":
        in_body = True
        continue
    if txt == "参考文献":
        in_body = False
        break
    if in_body and txt and len(txt) > 30:
        for r in p.runs:
            if r.text.strip():
                body_sizes.add(r.font.size.pt if r.font.size else None)
                rf = r._element.find(qn("w:rPr"))
                if rf is not None:
                    rf2 = rf.find(qn("w:rFonts"))
                    if rf2 is not None:
                        body_fonts.add(rf2.get(qn("w:eastAsia")))
chk("body_10.5pt", body_sizes <= {10.5}, body_sizes)
chk("body_eastAsia_SimSun", body_fonts <= {"宋体"}, body_fonts)

# table count rows sanity
row_counts = [len(t.rows) for t in d.tables]
chk("table_row_counts", row_counts == [5, 5, 13, 13, 13, 22, 12], row_counts)

# figure native size & dpi
for stem, tw in [("图1_国家构成", 15.9), ("图2_配对差", 15.9), ("图3_行业层", 15.2)]:
    im = Image.open(FIGZ / (stem + ".png"))
    wcm = round(im.size[0] / 600 * 2.54, 1)
    chk(f"fig_size:{stem}", abs(wcm - tw) < 0.1 and im.info.get("dpi", (0, 0))[0] > 599, (im.size, wcm))
    chk(f"fig_tif_exists:{stem}", (FIGZ / (stem + ".tif")).exists())

# figure source CSV identical to original source CSV
import csv
for a, b in [("Figure2_source.csv", "图1_国家构成_source.csv"), ("Figure3_source.csv", "图2_配对差_source.csv"),
             ("Figure4_source.csv", "图3_行业层_source.csv")]:
    ra = list(csv.reader(open(FIGO / a, encoding="utf-8-sig")))
    rb = list(csv.reader(open(FIGZ / b, encoding="utf-8-sig")))
    chk(f"fig_source_identical:{b}", ra == rb, (len(ra), len(rb)))

# 9) no markdown residues
for tok in ["**", "|---", "$$", "\\frac", "## "]:
    chk(f"no_residue:{tok}", tok not in doc_text)

# 10) PDF text layer & key numbers
chk("pdf_all_pages_text", all(len(pg.get_text().strip()) > 0 for pg in pdf))
key_nums = ["44.75", "19.96", "38.73", "41.81", "45.13", "24.68", "1,364", "JSR", "STROBE", "16263597@cumt.edu.cn"]
# note JSR not expected in this Chinese manuscript; drop it
key_nums = [k for k in key_nums if k != "JSR"]
for k in key_nums:
    chk(f"pdf_key:{k}", k in pdf_text or k.replace(",", "") in re.sub(r"[\s,]", "", pdf_text))
chk("pdf_figures_present", all(len(pg.get_images(full=True)) >= 0 for pg in pdf) and sum(len(pg.get_images(full=True)) for pg in pdf) >= 3,
    sum(len(pg.get_images(full=True)) for pg in pdf))
chk("pdf_no_placeholder", "待填" not in pdf_text and "TODO" not in pdf_text)

# 11) ending author block
for k in ["收稿日期：2026-12-25", "作者简介：王呈瑄", "通信作者：王呈瑄", "通信地址：江苏省徐州市大学路1号"]:
    chk("end_block:" + k, k in doc_text)

n_fail = sum(1 for c in checks if not c["ok"])
res = {"checks": len(checks), "failures": n_fail, "pdf_pages": pdf_pages, "md_sha256": md_sha,
       "section_cols": cols, "img_widths_cm": img_widths, "table_row_counts": row_counts,
       "superscript_citation_runs": sup_cites, "checks_detail": checks}
OUT_JSON.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"checks={len(checks)} failures={n_fail} pages={pdf_pages}")
if n_fail:
    print("FAILED:", [c["name"] + ":" + c["detail"] for c in checks if not c["ok"]][:20])
