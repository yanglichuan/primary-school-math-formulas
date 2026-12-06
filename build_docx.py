"""生成可打印 A4 排版的小学数学公式大全 Word (.docx) 文档。"""

from pathlib import Path
from typing import List, Sequence, Tuple

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

from formulas_data import (
    CHAPTERS,
    CUBES_TABLE,
    FRACTION_DECIMAL_PERCENT,
    PI_MULTIPLES,
    SQUARES_TABLE,
    Chapter,
    Section,
)

# 配色方案：深海蓝主色 + 冰蓝表头 + 淡灰斑马纹 + 暖黄易错提醒（黑白打印同样清晰）
COLOR_PRIMARY = RGBColor(0x1B, 0x36, 0x5D)
COLOR_SECONDARY = RGBColor(0x2B, 0x5B, 0x84)
COLOR_TEXT = RGBColor(0x1F, 0x29, 0x37)
COLOR_MUTED = RGBColor(0x4B, 0x55, 0x63)
COLOR_TIP_TEXT = RGBColor(0x78, 0x35, 0x0F)

HEX_PRIMARY = "1B365D"
HEX_HEADER_BG = "E8F0F8"
HEX_ZEBRA_BG = "F8FAFC"
HEX_TIP_BG = "FFFBEB"
HEX_TIP_BORDER = "D97706"
HEX_BORDER = "CBD5E1"
HEX_BANNER_BG = "1B365D"

FONT_CN = "Microsoft YaHei"
FONT_LATIN = "Calibri"
OUTPUT_FILENAME = "小学数学公式大全（1-6年级打印版）.docx"


def set_run_font(
    run,
    size_pt: float,
    bold: bool = False,
    color: RGBColor = COLOR_TEXT,
    font_cn: str = FONT_CN,
) -> None:
    """统一设置中英文字体、字号、加粗和颜色。"""
    run.font.name = FONT_LATIN
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.font.color.rgb = color
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    rfonts.set(qn("w:eastAsia"), font_cn)
    rfonts.set(qn("w:ascii"), FONT_LATIN)
    rfonts.set(qn("w:hAnsi"), FONT_LATIN)


def set_cell_shading(cell, fill_hex: str) -> None:
    """设置单元格背景色。"""
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_cell_margins(cell, top: int = 80, bottom: int = 80, left: int = 120, right: int = 120) -> None:
    """设置单元格内边距（单位：dxa，1pt = 20 dxa）。"""
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tc_mar.append(node)
    tc_pr.append(tc_mar)


def set_table_borders(table, border_hex: str = HEX_BORDER) -> None:
    """为表格应用简洁清晰的细边框。"""
    tbl_pr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'  <w:top w:val="single" w:sz="6" w:space="0" w:color="{HEX_PRIMARY}"/>'
        f'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="{HEX_PRIMARY}"/>'
        f'  <w:left w:val="none"/>'
        f'  <w:right w:val="none"/>'
        f'  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f'  <w:insideV w:val="single" w:sz="4" w:space="0" w:color="{border_hex}"/>'
        f"</w:tblBorders>"
    )
    tbl_pr.append(borders)


def mark_row_as_header(row) -> None:
    """跨页时自动重复表头，并禁止表头行被拆分。"""
    tr_pr = row._tr.get_or_add_trPr()
    tr_pr.append(OxmlElement("w:tblHeader"))
    tr_pr.append(OxmlElement("w:cantSplit"))


def prevent_row_split(row) -> None:
    """禁止单行跨页截断，保证打印整洁。"""
    tr_pr = row._tr.get_or_add_trPr()
    tr_pr.append(OxmlElement("w:cantSplit"))


def add_page_number_field(paragraph, field_name: str) -> None:
    """插入 Word 动态页码域（PAGE 或 NUMPAGES）。"""
    run_begin = paragraph.add_run()
    set_run_font(run_begin, 8.5, color=COLOR_MUTED)
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    run_begin._r.append(fld_begin)

    run_instr = paragraph.add_run()
    set_run_font(run_instr, 8.5, color=COLOR_MUTED)
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = f" {field_name} "
    run_instr._r.append(instr)

    run_end = paragraph.add_run()
    set_run_font(run_end, 8.5, color=COLOR_MUTED)
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run_end._r.append(fld_end)


def configure_page_layout(doc: Document) -> None:
    """配置 A4 纸张、打印边距及页眉页脚。"""
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(1.8)
    section.bottom_margin = Cm(1.8)
    section.left_margin = Cm(1.6)
    section.right_margin = Cm(1.6)
    section.different_first_page_header_footer = True

    header_para = section.header.paragraphs[0]
    header_para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    header_run = header_para.add_run("小学数学公式大全（1—6年级通用打印版）")
    set_run_font(header_run, 8.5, color=COLOR_MUTED)

    for footer in (section.first_page_footer, section.footer):
        footer_para = footer.paragraphs[0]
        footer_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r1 = footer_para.add_run("第 ")
        set_run_font(r1, 8.5, color=COLOR_MUTED)
        add_page_number_field(footer_para, "PAGE")
        r2 = footer_para.add_run(" 页 / 共 ")
        set_run_font(r2, 8.5, color=COLOR_MUTED)
        add_page_number_field(footer_para, "NUMPAGES")
        r3 = footer_para.add_run(" 页")
        set_run_font(r3, 8.5, color=COLOR_MUTED)


def add_title_banner(doc: Document) -> None:
    """在首页顶部添加紧凑美观的标题横幅与使用说明（节省打印纸张）。"""
    banner = doc.add_table(rows=1, cols=1)
    banner.alignment = WD_TABLE_ALIGNMENT.CENTER
    banner.autofit = False
    cell = banner.cell(0, 0)
    cell.width = Cm(17.8)
    set_cell_shading(cell, HEX_BANNER_BG)
    set_cell_margins(cell, top=180, bottom=180, left=220, right=220)

    p_title = cell.paragraphs[0]
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(4)
    r_title = p_title.add_run("小学数学公式大全（1—6年级通用打印版）")
    set_run_font(r_title, 18, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))

    p_sub = cell.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(0)
    r_sub = p_sub.add_run(
        "依据《义务教育数学课程标准（2022年版）》及人教版教材整理  ·  公式精准  ·  附简单示例与易错提醒"
    )
    set_run_font(r_sub, 9.5, color=RGBColor(0xDB, 0xEA, 0xFE))

    p_toc = doc.add_paragraph()
    p_toc.paragraph_format.space_before = Pt(8)
    p_toc.paragraph_format.space_after = Pt(6)
    r_label = p_toc.add_run("目录导览：")
    set_run_font(r_label, 9.5, bold=True, color=COLOR_PRIMARY)
    toc_text = (
        "一、四则运算与运算律  |  二、分数百分数与比例  |  三、因数倍数与整除  |  "
        "四、平面图形  |  五、立体图形  |  六、单位换算  |  七、经典应用题  |  八、常用计算速记表"
    )
    r_toc = p_toc.add_run(toc_text)
    set_run_font(r_toc, 9, color=COLOR_MUTED)


def add_chapter_heading(doc: Document, number: str, title: str, subtitle: str) -> None:
    """添加章节标题（带底部强调线与防孤立设置）。"""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True

    p_pr = p._p.get_or_add_pPr()
    p_bdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'  <w:bottom w:val="single" w:sz="12" w:space="3" w:color="{HEX_PRIMARY}"/>'
        f"</w:pBdr>"
    )
    p_pr.append(p_bdr)

    r_num = p.add_run(f"{number}  ")
    set_run_font(r_num, 13, bold=True, color=COLOR_SECONDARY)
    r_title = p.add_run(title)
    set_run_font(r_title, 13, bold=True, color=COLOR_PRIMARY)

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_before = Pt(2)
    p_sub.paragraph_format.space_after = Pt(5)
    p_sub.paragraph_format.keep_with_next = True
    r_sub = p_sub.add_run(subtitle)
    set_run_font(r_sub, 8.8, color=COLOR_MUTED)


def add_section_heading(doc: Document, title: str) -> None:
    """添加小节标题。"""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(7)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(f"■ {title}")
    set_run_font(r, 10.5, bold=True, color=COLOR_SECONDARY)


def add_tip_box(doc: Document, tips: Sequence[str]) -> None:
    """添加暖黄色“易错提醒”提示框。"""
    if not tips:
        return
    box = doc.add_table(rows=1, cols=1)
    box.alignment = WD_TABLE_ALIGNMENT.CENTER
    box.autofit = False
    prevent_row_split(box.rows[0])
    cell = box.cell(0, 0)
    cell.width = Cm(17.8)
    set_cell_shading(cell, HEX_TIP_BG)
    set_cell_margins(cell, top=70, bottom=70, left=140, right=120)

    tc_pr = cell._tc.get_or_add_tcPr()
    tc_pr.append(
        parse_xml(
            f'<w:tcBorders {nsdecls("w")}>'
            f'  <w:left w:val="single" w:sz="18" w:space="0" w:color="{HEX_TIP_BORDER}"/>'
            f'  <w:top w:val="single" w:sz="4" w:space="0" w:color="FDE68A"/>'
            f'  <w:right w:val="single" w:sz="4" w:space="0" w:color="FDE68A"/>'
            f'  <w:bottom w:val="single" w:sz="4" w:space="0" w:color="FDE68A"/>'
            f"</w:tcBorders>"
        )
    )

    for idx, tip in enumerate(tips):
        para = cell.paragraphs[0] if idx == 0 else cell.add_paragraph()
        para.paragraph_format.space_before = Pt(0 if idx == 0 else 2)
        para.paragraph_format.space_after = Pt(0)
        para.paragraph_format.line_spacing = 1.15
        prefix = "★ 易错提醒：" if idx == 0 else "★ 补充提醒："
        r_pre = para.add_run(prefix)
        set_run_font(r_pre, 8.8, bold=True, color=COLOR_TIP_TEXT)
        r_body = para.add_run(tip)
        set_run_font(r_body, 8.8, color=COLOR_TIP_TEXT)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(3)


def populate_cell_lines(cell, text: str, size_pt: float, bold: bool = False, color: RGBColor = COLOR_TEXT) -> None:
    """将多行文本整齐写入单元格，保持舒适行距。"""
    lines = text.split("\n")
    for idx, line in enumerate(lines):
        para = cell.paragraphs[0] if idx == 0 else cell.add_paragraph()
        para.paragraph_format.space_before = Pt(0)
        para.paragraph_format.space_after = Pt(1.5 if idx < len(lines) - 1 else 0)
        para.paragraph_format.line_spacing = 1.15
        run = para.add_run(line)
        set_run_font(run, size_pt, bold=bold, color=color)


def add_section_table(doc: Document, section: Section) -> None:
    """渲染一个小节的公式表格。"""
    col_widths = [Cm(3.4), Cm(6.7), Cm(6.2), Cm(1.5)]
    headers = ["名称 / 图形", "核心公式与性质", "简单示例（已验算）", "年级"]

    table = doc.add_table(rows=1, cols=4)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    set_table_borders(table)

    hdr_row = table.rows[0]
    mark_row_as_header(hdr_row)
    for col_idx, title in enumerate(headers):
        cell = hdr_row.cells[col_idx]
        cell.width = col_widths[col_idx]
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_shading(cell, HEX_HEADER_BG)
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if col_idx == 3 else WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(title)
        set_run_font(r, 9.2, bold=True, color=COLOR_PRIMARY)

    for row_idx, item in enumerate(section.items):
        row = table.add_row()
        prevent_row_split(row)
        use_zebra = row_idx % 2 == 1
        values = [item.name, item.formula, item.example, item.grade]
        for col_idx, val in enumerate(values):
            cell = row.cells[col_idx]
            cell.width = col_widths[col_idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            if use_zebra:
                set_cell_shading(cell, HEX_ZEBRA_BG)
            set_cell_margins(cell, top=70, bottom=70, left=100, right=100)
            if col_idx == 0:
                populate_cell_lines(cell, val, 9.0, bold=True, color=COLOR_PRIMARY)
            elif col_idx == 1:
                populate_cell_lines(cell, val, 9.0, bold=False, color=COLOR_TEXT)
            elif col_idx == 2:
                populate_cell_lines(cell, val, 8.7, bold=False, color=COLOR_MUTED)
            else:
                cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                populate_cell_lines(cell, val, 8.2, bold=False, color=COLOR_MUTED)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(4)


def add_compact_grid_table(
    doc: Document,
    entries: List[str],
    cols: int,
    header_title: str,
) -> None:
    """将速记条目排成多列紧凑网格表，方便贴墙背诵。"""
    rows_needed = (len(entries) + cols - 1) // cols
    table = doc.add_table(rows=rows_needed + 1, cols=cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    set_table_borders(table)

    col_width = Cm(17.8 / cols)

    # 合并首行作为小表头
    hdr_row = table.rows[0]
    mark_row_as_header(hdr_row)
    merged = hdr_row.cells[0]
    for c in range(1, cols):
        merged = merged.merge(hdr_row.cells[c])
    set_cell_shading(merged, HEX_HEADER_BG)
    set_cell_margins(merged, top=70, bottom=70, left=100, right=100)
    r_hdr = merged.paragraphs[0].add_run(header_title)
    set_run_font(r_hdr, 9.3, bold=True, color=COLOR_PRIMARY)

    for r_idx in range(rows_needed):
        row = table.rows[r_idx + 1]
        prevent_row_split(row)
        use_zebra = r_idx % 2 == 1
        for c_idx in range(cols):
            cell = row.cells[c_idx]
            cell.width = col_width
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            if use_zebra:
                set_cell_shading(cell, HEX_ZEBRA_BG)
            set_cell_margins(cell, top=55, bottom=55, left=80, right=80)
            entry_idx = r_idx * cols + c_idx
            text = entries[entry_idx] if entry_idx < len(entries) else ""
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(text)
            set_run_font(run, 8.8, color=COLOR_TEXT)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(5)


def add_chapter_eight_reference_tables(doc: Document) -> None:
    """添加第八章：常用计算速记表（π倍数、平方立方、分数小数百分数互化）。"""
    add_chapter_heading(
        doc,
        "第八章",
        "常用计算速记表（建议打印贴书桌）",
        "熟记这些高频数据，计算圆、圆柱、分数百分数题目速度翻倍、准确率大幅提升",
    )

    pi_entries = [f"{k}π = {val}" for k, val in PI_MULTIPLES]
    add_compact_grid_table(doc, pi_entries, cols=6, header_title="8.1 常用 π 倍数速记表（π 取 3.14）")

    sq_entries = [f"{n}² = {sq}" for n, sq in SQUARES_TABLE]
    add_compact_grid_table(doc, sq_entries, cols=5, header_title="8.2 常用平方数速记表（1² — 20²）")

    cube_entries = [f"{n}³ = {cb}" for n, cb in CUBES_TABLE]
    add_compact_grid_table(doc, cube_entries, cols=5, header_title="8.3 常用立方数速记表（1³ — 10³）")

    fdp_entries = [f"{frac} = {dec} = {pct}" for frac, dec, pct in FRACTION_DECIMAL_PERCENT]
    add_compact_grid_table(doc, fdp_entries, cols=4, header_title="8.4 常用分数—小数—百分数互化速记表")


def build_document(output_path: Path) -> Path:
    """构建完整的小学数学公式大全 Word 文档并保存。"""
    doc = Document()
    configure_page_layout(doc)
    add_title_banner(doc)

    for chapter in CHAPTERS:
        add_chapter_heading(doc, chapter.number, chapter.title, chapter.subtitle)
        for section in chapter.sections:
            add_section_heading(doc, section.title)
            add_section_table(doc, section)
            add_tip_box(doc, section.tips)

    add_chapter_eight_reference_tables(doc)
    doc.save(str(output_path))
    return output_path


def main() -> None:
    """入口函数：在当前目录生成 Word 文档。"""
    output_path = Path(__file__).resolve().parent / OUTPUT_FILENAME
    saved = build_document(output_path)
    print(f"已成功生成打印版 Word 文档：{saved}")


if __name__ == "__main__":
    main()
