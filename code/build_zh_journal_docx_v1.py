# -*- coding: utf-8 -*-
"""按《中国安全生产科学技术》投稿须知把 Manuscript_zh_v1.md 排成双栏 A4 期刊版 DOCX。

依据：论文流水线/_src/paper-rejections/_zgaq_req.txt（投稿须知 2026-11-20 抓取）
- 五号（10.5pt）正文，中文宋体，英文 Times New Roman，双栏；
- 论文题目 ≤25 汉字；中英文摘要、关键词 4~6 个；中图分类号；
- 图表中英文对照标题、三线表、表内 6 号（7.5pt）、注：置图表下方；
- 正文引用右上角上标方括号；
- 文末作者简介与通信作者信息；
- A4 8~9 页版面。

排版不改 Manuscript_zh_v1.md 的正文文字与数字。
"""
import re, sys, copy, json, tempfile, zipfile, subprocess
from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat伤害类型行业")
SRC_MD = ROOT / "Manuscript_zh_v1.md"
FIG_DIR = ROOT / "figures"
OUT_DOCX = ROOT / "Manuscript_zh_v1_期刊排版.docx"
OUT_CHECK = ROOT / "build_zh_journal_docx_v1_check.json"
PANDOC = r"C:\Users\ThinkBook\Tools\pandoc\pandoc.exe"

FONT_CN = "宋体"
FONT_EN = "Times New Roman"
BODY = 10.5   # 五号
SMALL = 9.0   # 小五
TINY = 7.5    # 六号
BODY_LEADING = Pt(11.6)  # 固定行距 11.6pt（五号正文，双栏紧凑）

def set_run(run, size=BODY, bold=False, cn=FONT_CN, en=FONT_EN, superscript=None, italic=False):
    run.font.name = en
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts"); rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), en); rFonts.set(qn("w:hAnsi"), en); rFonts.set(qn("w:eastAsia"), cn)
    if superscript is not None:
        run.font.superscript = superscript
    return run

def para(doc_or_cell, text="", size=BODY, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
         first_indent=None, before=0, after=0, line=1.0, keep_next=False,
         left_indent=None, hanging=None):
    p = doc_or_cell.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    if first_indent is not None:
        pf.first_line_indent = Pt(first_indent)
    if left_indent is not None:
        pf.left_indent = Pt(left_indent)
    if hanging is not None:
        pf.first_line_indent = Pt(-hanging)
    pf.space_before = Pt(before); pf.space_after = Pt(after)
    pf.line_spacing = line
    if keep_next:
        pf.keep_with_next = True
    if text:
        r = p.add_run(text); set_run(r, size, bold)
    return p

CITE_RE = re.compile(r"(\[\d+(?:\s*[,\-–]\s*\d+)*\])")

def add_runs_with_citations(p, text, size=BODY, bold=False):
    for seg in CITE_RE.split(text):
        if not seg:
            continue
        r = p.add_run(seg)
        if CITE_RE.fullmatch(seg):
            set_run(r, size, bold, superscript=True)
        else:
            set_run(r, size, bold)

def heading(doc, text, level=1):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.space_before = Pt(4 if level == 1 else 2)
    pf.space_after = Pt(1)
    pf.line_spacing = Pt(11.8)
    pf.keep_with_next = True
    set_run(p.add_run(text), BODY, True)
    return p

def extract_omml(latex):
    tmp = Path(tempfile.mkdtemp(prefix="zh_math_"))
    mdf = tmp / "m.md"; dx = tmp / "m.docx"
    mdf.write_text(f"${latex}$\n", encoding="utf-8")
    r = subprocess.run([PANDOC, str(mdf), "-o", str(dx)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    with zipfile.ZipFile(dx) as z:
        xml = z.read("word/document.xml")
    from lxml import etree
    M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
    root = etree.fromstring(xml)
    omaths = root.findall(f".//{{{M_NS}}}oMath")
    assert omaths, "no oMath produced"
    return copy.deepcopy(omaths[0])

lines = SRC_MD.read_text(encoding="utf-8").splitlines()
assert lines[0].startswith(">")
v03 = (ROOT / "Manuscript_draft_v0.3.md").read_text(encoding="utf-8").splitlines()
EN_TITLE = next(l[2:].strip() for l in v03 if l.startswith("# "))

# ---------- Document ----------
doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21.0); sec.page_height = Cm(29.7)
sec.left_margin = Cm(1.8); sec.right_margin = Cm(1.8)
sec.top_margin = Cm(1.8); sec.bottom_margin = Cm(1.8)
sec.header_distance = Cm(1.0); sec.footer_distance = Cm(1.0)

st = doc.styles["Normal"]
st.font.name = FONT_EN; st.font.size = Pt(BODY)
st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT_CN)
st.paragraph_format.space_before = Pt(0); st.paragraph_format.space_after = Pt(0)
st.paragraph_format.line_spacing = BODY_LEADING

def set_cols(section, n, space=340):
    sectPr = section._sectPr
    cols = sectPr.find(qn("w:cols"))
    if cols is None:
        cols = OxmlElement("w:cols"); sectPr.append(cols)
    cols.set(qn("w:num"), str(n)); cols.set(qn("w:space"), str(space)); cols.set(qn("w:equalWidth"), "1")

# ===== Section 1: title block =====
set_cols(doc.sections[0], 1)
title = lines[2][2:].strip()
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(5); p.paragraph_format.line_spacing = 1.0
set_run(p.add_run(title), 18.0, True)

author = lines[4].replace("**作者：**", "").strip()
p = para(doc, "", 12.0, False, WD_ALIGN_PARAGRAPH.CENTER, before=0, after=1, line=1.0)
set_run(p.add_run(author), 12.0, False)

aff = lines[6].replace("**单位：**", "").strip()
p = para(doc, "", SMALL, False, WD_ALIGN_PARAGRAPH.CENTER, before=0, after=3, line=1.0)
set_run(p.add_run("（" + aff + "）"), SMALL, False)

abs_line = lines[14].strip()
p = para(doc, "", SMALL, False, WD_ALIGN_PARAGRAPH.JUSTIFY, before=0, after=2, line=1.05)
set_run(p.add_run("摘要："), SMALL, True)
set_run(p.add_run(abs_line), SMALL, False)

kw_line = lines[16].replace("**关键词：**", "").strip().replace("，", "；")
p = para(doc, "", SMALL, False, WD_ALIGN_PARAGRAPH.LEFT, before=0, after=1, line=1.0)
set_run(p.add_run("关键词："), SMALL, True)
set_run(p.add_run(kw_line), SMALL, False)

p = para(doc, "", SMALL, False, WD_ALIGN_PARAGRAPH.LEFT, before=0, after=4, line=1.0)
set_run(p.add_run("中图分类号：X928　　文献标志码：A"), SMALL, False)

p = para(doc, "", 14.0, True, WD_ALIGN_PARAGRAPH.CENTER, before=3, after=1, line=1.0)
set_run(p.add_run(EN_TITLE), 14.0, True)
p = para(doc, "", BODY, False, WD_ALIGN_PARAGRAPH.CENTER, before=0, after=0, line=1.0)
set_run(p.add_run("WANG Chengxuan"), BODY, False)
p = para(doc, "", SMALL, False, WD_ALIGN_PARAGRAPH.CENTER, before=0, after=2, line=1.0)
set_run(p.add_run("(School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China)"), SMALL, False)

en_abs = lines[20].strip().replace("**", "")
p = para(doc, "", SMALL, False, WD_ALIGN_PARAGRAPH.JUSTIFY, before=0, after=1, line=1.05)
set_run(p.add_run("Abstract: "), SMALL, True)
for seg in re.split(r"(Purpose:|Methods:|Results:|Conclusions:)", en_abs):
    if not seg:
        continue
    r = p.add_run(seg)
    set_run(r, SMALL, seg in ("Purpose:", "Methods:", "Results:", "Conclusions:"))

en_kw = lines[22].replace("**Keywords:**", "").strip()
p = para(doc, "", SMALL, False, WD_ALIGN_PARAGRAPH.LEFT, before=0, after=3, line=1.0)
set_run(p.add_run("Keywords: "), SMALL, True)
set_run(p.add_run(en_kw), SMALL, False)

# ===== Section 2: two-column body + refs + figures + supplement + author block =====
doc.add_section(WD_SECTION.CONTINUOUS)
set_cols(doc.sections[-1], 2, 340)

start_body = next(i for i, l in enumerate(lines) if l.startswith("## 1 "))
end_body = next(i for i, l in enumerate(lines) if l.strip() == "## 表")

formula_done = False
i = start_body
while i < end_body:
    s = lines[i].strip()
    if not s:
        i += 1; continue
    if s.startswith("### "):
        heading(doc, s[4:].strip(), 2); i += 1; continue
    if s.startswith("## "):
        heading(doc, s[3:].strip(), 1); i += 1; continue
    if s.startswith("|"):
        i += 1; continue
    if s.startswith("**") and s.endswith("**") and "：" in s:
        pass
    if s.startswith("**") and "：" in s and s.endswith("。"):
        # 数据可用性段含长 URL，两端对齐会把末行拉成大字距，改左对齐
        _al = WD_ALIGN_PARAGRAPH.LEFT if s.startswith("**数据可用性：**") else WD_ALIGN_PARAGRAPH.JUSTIFY
        p = para(doc, "", BODY, False, _al, first_indent=21, line=BODY_LEADING)
        m = re.match(r"\*\*(.+?)\*\*(.*)", s)
        set_run(p.add_run(m.group(1)), BODY, True)
        set_run(p.add_run(m.group(2)), BODY, False)
        i += 1; continue
    if s.startswith("[") and "]" in s:
        para(doc, s, SMALL, False, WD_ALIGN_PARAGRAPH.JUSTIFY, line=Pt(11.0), left_indent=18, hanging=18)
        i += 1; continue
    if "Share_c = N_c / Σ_{k=1}^{12} N_k" in s:
        before, after = s.split("Share_c = N_c / Σ_{k=1}^{12} N_k", 1)
        p = para(doc, "", BODY, False, WD_ALIGN_PARAGRAPH.JUSTIFY, first_indent=21, line=BODY_LEADING)
        add_runs_with_citations(p, before, BODY)
        p._p.append(extract_omml(r"\mathrm{Share}_c = N_c / \sum_{k=1}^{12} N_k"))
        add_runs_with_citations(p, after, BODY)
        formula_done = True
        i += 1; continue
    p = para(doc, "", BODY, False, WD_ALIGN_PARAGRAPH.JUSTIFY, first_indent=21, line=BODY_LEADING)
    add_runs_with_citations(p, s.replace("**", ""), BODY)
    i += 1

# ===== Section 3: single-column tables =====
doc.add_section(WD_SECTION.CONTINUOUS)
set_cols(doc.sections[-1], 1)

tbl_start = next(i for i, l in enumerate(lines) if l.strip() == "## 表")

def set_cell_text(cell, text, bold=False, align=WD_ALIGN_PARAGRAPH.CENTER, size=TINY):
    cell.text = ""
    p = cell.paragraphs[0]; p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(0); pf.space_after = Pt(0); pf.line_spacing = Pt(8.4)
    set_run(p.add_run(text), size, bold)
    tcPr = cell._tc.get_or_add_tcPr()
    vAlign = OxmlElement("w:vAlign"); vAlign.set(qn("w:val"), "center"); tcPr.append(vAlign)

def set_table_borders_three_line(table):
    tbl = table._tbl; tblPr = tbl.tblPr
    for el in tblPr.findall(qn("w:tblBorders")):
        tblPr.remove(el)
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "bottom"):
        el = OxmlElement("w:" + edge)
        el.set(qn("w:val"), "single"); el.set(qn("w:sz"), "12"); el.set(qn("w:space"), "0"); el.set(qn("w:color"), "000000")
        borders.append(el)
    for edge in ("left", "right", "insideH", "insideV"):
        el = OxmlElement("w:" + edge)
        el.set(qn("w:val"), "none"); el.set(qn("w:sz"), "0"); el.set(qn("w:space"), "0"); el.set(qn("w:color"), "auto")
        borders.append(el)
    # insert tblBorders in schema order: after tblInd/tblW etc -> before tblLayout/tblCellMar/tblLook
    look = tblPr.find(qn("w:tblLook"))
    if look is not None:
        look.addprevious(borders)
    else:
        tblPr.append(borders)
    for cell in table.rows[0].cells:
        tcPr = cell._tc.get_or_add_tcPr()
        for old in tcPr.findall(qn("w:tcBorders")):
            tcPr.remove(old)
        tcB = OxmlElement("w:tcBorders")
        bottom = OxmlElement("w:bottom")
        bottom.set(qn("w:val"), "single"); bottom.set(qn("w:sz"), "8"); bottom.set(qn("w:space"), "0"); bottom.set(qn("w:color"), "000000")
        tcB.append(bottom); tcPr.append(tcB)
    tblW = tblPr.find(qn("w:tblW"))
    if tblW is None:
        tblW = OxmlElement("w:tblW"); tblPr.append(tblW)
    tblW.set(qn("w:type"), "pct"); tblW.set(qn("w:w"), "5000")
    # remove existing cell margins and insert new before tblLook
    for old in tblPr.findall(qn("w:tblCellMar")):
        tblPr.remove(old)
    mar = OxmlElement("w:tblCellMar")
    for side in ("top", "bottom", "left", "right"):
        el = OxmlElement("w:" + side)
        el.set(qn("w:w"), "20" if side in ("left", "right") else "6"); el.set(qn("w:type"), "dxa")
        mar.append(el)
    look = tblPr.find(qn("w:tblLook"))
    if look is not None:
        look.addprevious(mar)
    else:
        tblPr.append(mar)

def pick_col_widths(headers):
    """按表型给显式列宽（cm），避免自动布局把 CI 与行业列挤成两行。"""
    n = len(headers)
    if headers[0] == "年份" and n == 9:
        return [1.2, 1.5, 1.8, 1.5, 2.2, 1.7, 1.7, 1.7, 1.7]          # 表1
    if headers[0] == "代码" and "伤害类型" in headers and n == 6:
        return [1.4, 5.0, 3.4, 2.0, 3.4, 2.0]                       # 表2
    if headers[0] == "代码" and "伤害类型" in headers and n == 9:
        return [1.35, 2.65, 3.15, 2.7, 1.2, 1.35, 1.15, 1.5, 1.35]  # 表3
    if headers[0] == "代码" and headers[1].startswith("D_GE4 n=23"):
        return [1.35, 2.2, 2.1, 1.3, 1.5, 2.0, 2.1, 1.3, 1.4]        # 表4
    if headers[0] == "行业" and "并列" in headers:
        return [4.8, 1.0, 1.9, 1.9, 1.9, 1.9, 1.6, 1.2]             # 表5 Panel A
    if headers[0] == "行业" and "n对" in headers:
        return [1.1, 0.9, 1.9, 3.0, 1.3, 1.3, 1.9, 3.0, 1.3, 1.3]  # 表5 Panel B
    return None


def add_md_table(md_rows, col_widths_cm=None):
    headers = md_rows[0]; rows = md_rows[1:]
    t = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    if col_widths_cm is None:
        col_widths_cm = pick_col_widths(headers)
    t.autofit = col_widths_cm is None
    for j, h in enumerate(headers):
        set_cell_text(t.rows[0].cells[j], h, bold=True)
    for ri, row in enumerate(rows, start=1):
        for j, val in enumerate(row):
            al = WD_ALIGN_PARAGRAPH.CENTER
            if j == 0 and (len(val) > 6 or any(c > '\u4e00' for c in val) and len(val) > 4):
                al = WD_ALIGN_PARAGRAPH.LEFT
            set_cell_text(t.rows[ri].cells[j], val, bold=False, align=al)
    if col_widths_cm and len(col_widths_cm) == len(headers):
        for row in t.rows:
            for j, w in enumerate(col_widths_cm):
                row.cells[j].width = Cm(w)
        # fixed layout + grid columns
        tblPr = t._tbl.tblPr
        for old in tblPr.findall(qn("w:tblLayout")):
            tblPr.remove(old)
        layout = OxmlElement("w:tblLayout"); layout.set(qn("w:type"), "fixed")
        look = tblPr.find(qn("w:tblLook"))
        if look is not None:
            look.addprevious(layout)
        else:
            tblPr.append(layout)
        grid = t._tbl.find(qn("w:tblGrid"))
        if grid is not None:
            for gc, w in zip(grid.findall(qn("w:gridCol")), col_widths_cm):
                gc.set(qn("w:w"), str(int(w * 567)))  # cm -> twips
    trPr = t.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
    for row in t.rows:
        trPr = row._tr.get_or_add_trPr()
        cs = OxmlElement("w:cantSplit"); cs.set(qn("w:val"), "true"); trPr.append(cs)
    set_table_borders_three_line(t)
    return t

def parse_md_table_block(start):
    rows = []; j = start
    while j < len(lines) and lines[j].strip().startswith("|"):
        raw = lines[j].strip()
        cells = [c.strip() for c in raw.strip("|").split("|")]
        if not all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells):
            rows.append(cells)
        j += 1
    return rows, j

table_count = 0
i = tbl_start + 1
while i < len(lines):
    s = lines[i].strip()
    if not s:
        i += 1; continue
    if s.startswith("### 表"):
        cap = s[4:].strip()
        p = para(doc, "", SMALL, True, WD_ALIGN_PARAGRAPH.CENTER, before=5, after=1, keep_next=True, line=1.0)
        set_run(p.add_run(cap), SMALL, True)
        i += 1
        while i < len(lines) and not lines[i].strip():
            i += 1
        if i < len(lines) and lines[i].strip().startswith("**Table"):
            p = para(doc, "", 8.0, False, WD_ALIGN_PARAGRAPH.CENTER, before=0, after=1, keep_next=True, line=1.0)
            set_run(p.add_run(lines[i].strip().replace("**", "")), 8.0, False)
            i += 1
        continue
    if s.startswith("Panel "):
        p = para(doc, "", 8.0, True, WD_ALIGN_PARAGRAPH.LEFT, before=1, after=0, keep_next=True, line=1.0)
        set_run(p.add_run(s), 8.0, True)
        i += 1; continue
    if s.startswith("|"):
        rows, j = parse_md_table_block(i)
        add_md_table(rows)
        table_count += 1
        i = j; continue
    if s.startswith("注："):
        p = para(doc, "", 8.0, False, WD_ALIGN_PARAGRAPH.JUSTIFY, before=1, after=3, line=1.0)
        set_run(p.add_run(s), 8.0, False)
        i += 1; continue
    i += 1

# ===== 图1~图3（通栏 16 cm 原尺寸嵌入，图内 6 号字）=====
fig_start = next(i for i, l in enumerate(lines) if l.strip() == "## 图注")
fig_caps = {}
for k in range(fig_start, len(lines)):
    s = lines[k].strip()
    m = re.match(r"\*\*(图|Figure)\s*(\d+)\*\*\s*(.*)", s)
    if m:
        fig_caps.setdefault(int(m.group(2)), {})["zh" if m.group(1) == "图" else "en"] = s.replace("**", "")

FIG_DIR_ZH = ROOT / "figures_zh_journal"
fig_files = {
    1: FIG_DIR_ZH / "图1_国家构成.png",
    2: FIG_DIR_ZH / "图2_配对差.png",
    3: FIG_DIR_ZH / "图3_行业层.png",
}
from PIL import Image as _PILImage
for n in (1, 2, 3):
    img = _PILImage.open(fig_files[n])
    w_px, h_px = img.size
    w_cm = round(w_px / 600.0 * 2.54, 1)  # 600 dpi 原生尺寸
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(5); p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.keep_with_next = True; p.paragraph_format.line_spacing = 1.0
    p.add_run().add_picture(str(fig_files[n]), width=Cm(w_cm))
    c = fig_caps[n]
    p = para(doc, "", SMALL, False, WD_ALIGN_PARAGRAPH.JUSTIFY, before=0, after=1, line=1.0)
    m = re.match(r"(图\s*\d+)\s*(.*)", c["zh"])
    set_run(p.add_run(m.group(1)), SMALL, True)
    set_run(p.add_run("　" + m.group(2)), SMALL, False)
    p = para(doc, "", 7.5, False, WD_ALIGN_PARAGRAPH.JUSTIFY, before=0, after=4, line=1.0)
    m = re.match(r"(Figure\s*\d+)\s*(.*)", c["en"])
    set_run(p.add_run(m.group(1)), 7.5, True)
    set_run(p.add_run(" " + m.group(2)), 7.5, False)

# ===== 补充材料 =====
supp_start = next(i for i, l in enumerate(lines) if l.strip() == "## 补充材料")
heading(doc, "补充材料", 1)
for k in range(supp_start + 1, len(lines)):
    s = lines[k].strip()
    if s.startswith("- "):
        p = para(doc, "", SMALL, False, WD_ALIGN_PARAGRAPH.JUSTIFY, before=0, after=0, line=Pt(11.0), left_indent=12)
        set_run(p.add_run("· " + s[2:].strip()), SMALL, False)

# ===== 文末作者信息 =====
for txt in [
    "收稿日期：2026-12-25",
    "基金项目：无",
    "作者简介：王呈瑄（2007—），男，江苏徐州人，本科在读，研究方向为安全科学与工程。E-mail: 16263597@cumt.edu.cn",
    "通信作者：王呈瑄，E-mail: 16263597@cumt.edu.cn",
    "通信地址：江苏省徐州市大学路1号中国矿业大学安全工程学院（221116）；电话：15905213607；E-mail: 16263597@cumt.edu.cn",
]:
    p = para(doc, "", SMALL, False, WD_ALIGN_PARAGRAPH.LEFT, before=(4 if txt.startswith("收稿") else 0), after=0, line=1.0)
    set_run(p.add_run(txt), SMALL, False)

# ===== Footer page numbers =====
for si, section in enumerate(doc.sections):
    section.footer.is_linked_to_previous = (si > 0)
fp = doc.sections[0].footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = fp.add_run()
fld1 = OxmlElement("w:fldChar"); fld1.set(qn("w:fldCharType"), "begin")
instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = " PAGE "
fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "end")
run._r.append(fld1); run._r.append(instr); run._r.append(fld2)
run.font.size = Pt(9); run.font.name = FONT_EN

doc.save(OUT_DOCX)

d2 = Document(OUT_DOCX)
info = {
    "docx": str(OUT_DOCX),
    "sections": len(d2.sections),
    "section_cols": [s._sectPr.xpath("./w:cols/@w:num") for s in d2.sections],
    "tables": len(d2.tables),
    "inline_shapes": len(d2.inline_shapes),
    "paragraphs": len(d2.paragraphs),
    "formula_omml": formula_done,
    "title": title,
    "title_cjk_count": len(re.findall(r"[\u4e00-\u9fff]", title)),
    "margins_cm": [round(doc.sections[0].left_margin.cm, 2), round(doc.sections[0].top_margin.cm, 2)],
    "body_leading_pt": 11.6,
    "figures": "figures_zh_journal native 600dpi width (图1/图2 15.9 cm, 图3 15.2 cm)",
}
OUT_CHECK.write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(info, ensure_ascii=False, indent=2))
print("SAVED", OUT_DOCX)
