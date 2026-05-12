from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor


ROOT = Path(r"C:\Users\kurt1\Documents\New project 2")
OUT_DIR = ROOT / "time_tool_diagrams"
OUT_DIR.mkdir(exist_ok=True)
DOCX_OUT = ROOT / "Time is a Tool - detailed diagram guide CN.docx"

FONT_REG = r"C:\Windows\Fonts\msyh.ttc"
FONT_BOLD = r"C:\Windows\Fonts\msyhbd.ttc"

PALETTE = {
    "ink": "#172033",
    "muted": "#5F6B7A",
    "blue": "#2E6F95",
    "green": "#4F8B6A",
    "orange": "#D77A3D",
    "red": "#B85C5C",
    "yellow": "#F3C766",
    "pale_blue": "#E8F2F7",
    "pale_green": "#EAF5EF",
    "pale_orange": "#FFF0E5",
    "pale_red": "#F8EAEA",
    "paper": "#FBFAF6",
    "line": "#D9DEE5",
}


def font(size, bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)


def hex_to_rgb(value):
    value = value.lstrip("#")
    return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4))


def wrap_text(draw, text, fnt, max_width):
    lines = []
    for raw in text.split("\n"):
        current = ""
        for ch in raw:
            candidate = current + ch
            if draw.textbbox((0, 0), candidate, font=fnt)[2] <= max_width:
                current = candidate
            else:
                if current:
                    lines.append(current)
                current = ch
        if current:
            lines.append(current)
    return lines


def draw_wrapped(draw, xy, text, fnt, fill, max_width, line_gap=8, align="left"):
    x, y = xy
    lines = wrap_text(draw, text, fnt, max_width)
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=fnt)
        line_w = bbox[2] - bbox[0]
        tx = x
        if align == "center":
            tx = x + (max_width - line_w) / 2
        elif align == "right":
            tx = x + max_width - line_w
        draw.text((tx, y), line, font=fnt, fill=fill)
        y += (bbox[3] - bbox[1]) + line_gap
    return y


def rounded_box(draw, xy, fill, outline=None, radius=28, width=3):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def arrow(draw, start, end, fill, width=6):
    draw.line([start, end], fill=fill, width=width)
    angle = math.atan2(end[1] - start[1], end[0] - start[0])
    size = 20
    p1 = (end[0] - size * math.cos(angle - math.pi / 6), end[1] - size * math.sin(angle - math.pi / 6))
    p2 = (end[0] - size * math.cos(angle + math.pi / 6), end[1] - size * math.sin(angle + math.pi / 6))
    draw.polygon([end, p1, p2], fill=fill)


def canvas(title, subtitle=None, w=1800, h=1100):
    img = Image.new("RGB", (w, h), hex_to_rgb(PALETTE["paper"]))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, w, 118), fill=hex_to_rgb("#F4F0E8"))
    d.text((70, 34), title, font=font(42, True), fill=hex_to_rgb(PALETTE["ink"]))
    if subtitle:
        d.text((70, 84), subtitle, font=font(22), fill=hex_to_rgb(PALETTE["muted"]))
    return img, d


def overview_diagram():
    img, d = canvas("Time is a Tool：五个核心时间工具总览", "从“被时间推着走”转为“主动设计时间的价值与速度”")
    cx, cy = 900, 555
    rounded_box(d, (675, 405, 1125, 705), hex_to_rgb("#FFFFFF"), hex_to_rgb(PALETTE["blue"]), 38, 5)
    draw_wrapped(d, (715, 455), "核心主张\n时间不是固定背景，\n而是可被未来、路径、\n截止期、他人和复盘重塑的工具。", font(28, True), hex_to_rgb(PALETTE["ink"]), 370, 10, "center")
    items = [
        ("01", "未来过滤现在", "目标决定你看见什么、拒绝什么、走哪条路。", 900, 210, PALETTE["blue"], PALETTE["pale_blue"]),
        ("02", "时间速度", "同一段距离，越快抵达，时间价值越高。", 1360, 390, PALETTE["green"], PALETTE["pale_green"]),
        ("03", "极限截止期", "短而硬的期限压出噪音，逼出关键路径。", 1185, 835, PALETTE["orange"], PALETTE["pale_orange"]),
        ("04", "复制时间", "用团队、系统、伙伴和杠杆让时间叠加。", 615, 835, PALETTE["red"], PALETTE["pale_red"]),
        ("05", "掌控过去", "把过去当比赛录像，提炼经验而不是重复身份。", 440, 390, "#7A5FA6", "#EEE8F7"),
    ]
    for num, title, desc, x, y, c, fill in items:
        rounded_box(d, (x - 220, y - 95, x + 220, y + 95), hex_to_rgb(fill), hex_to_rgb(c), 30, 4)
        d.ellipse((x - 205, y - 78, x - 145, y - 18), fill=hex_to_rgb(c))
        d.text((x - 191, y - 70), num, font=font(23, True), fill="white")
        d.text((x - 130, y - 75), title, font=font(28, True), fill=hex_to_rgb(PALETTE["ink"]))
        draw_wrapped(d, (x - 190, y - 28), desc, font(21), hex_to_rgb(PALETTE["muted"]), 380, 6)
        arrow(d, (cx + (x - cx) * 0.34, cy + (y - cy) * 0.34), (cx + (x - cx) * 0.72, cy + (y - cy) * 0.72), hex_to_rgb(c), 5)
    path = OUT_DIR / "01_overview.png"
    img.save(path, quality=95)
    return path


def future_filter_diagram():
    img, d = canvas("图解一：未来是现在的过滤器", "不是从现状推目标，而是从更大的未来反向设计当下")
    boxes = [
        ("未来身份 / 目标", "你要成为谁？\n你要覆盖哪段距离？\n目标质量决定路径质量。", 90, 250, PALETTE["pale_blue"], PALETTE["blue"]),
        ("过滤器", "保留：信号、机会、关键人、关键约束\n剔除：噪音、低杠杆、旧身份、伪忙碌", 535, 250, "#FFFFFF", PALETTE["ink"]),
        ("现在的选择", "日程、承诺、学习、雇佣、产品、渠道\n都被未来重新排序。", 980, 250, PALETTE["pale_green"], PALETTE["green"]),
        ("更快的尺度", "清晰度 ↑\n确定性 ↑\n速度 ↑\n复杂度 ↓", 1425, 250, PALETTE["pale_orange"], PALETTE["orange"]),
    ]
    for title, body, x, y, fill, outline in boxes:
        rounded_box(d, (x, y, x + 315, y + 290), hex_to_rgb(fill), hex_to_rgb(outline), 28, 4)
        d.text((x + 32, y + 30), title, font=font(30, True), fill=hex_to_rgb(PALETTE["ink"]))
        draw_wrapped(d, (x + 32, y + 90), body, font(23), hex_to_rgb(PALETTE["muted"]), 250, 10)
    for x in [405, 850, 1295]:
        arrow(d, (x, 395), (x + 95, 395), hex_to_rgb(PALETTE["blue"]), 7)
    d.text((110, 700), "关键反转", font=font(31, True), fill=hex_to_rgb(PALETTE["ink"]))
    rounded_box(d, (105, 755, 1695, 945), hex_to_rgb("#FFFFFF"), hex_to_rgb(PALETTE["line"]), 24, 3)
    pairs = [
        ("普通模型", "过去 → 现在 → 未来：今年做 200 万，明年做 300 万。"),
        ("10X 模型", "未来 → 现在：三年内 10X，因此今天必须换路径、换标准、换团队。"),
        ("操作问题", "这个目标是否足够大、足够近，能迫使我今天删掉 80% 的低价值动作？"),
    ]
    x = 155
    for label, text in pairs:
        d.text((x, 790), label, font=font(25, True), fill=hex_to_rgb(PALETTE["blue"]))
        draw_wrapped(d, (x, 835), text, font(22), hex_to_rgb(PALETTE["ink"]), 440, 8)
        x += 520
    path = OUT_DIR / "02_future_filter.png"
    img.save(path, quality=95)
    return path


def speed_diagram():
    img, d = canvas("图解二：时间速度 = 距离 / 时间", "真正的问题不是“用了多久”，而是“在这段时间覆盖了多大距离”")
    d.text((120, 210), "同一目标距离：从 100 万到 1000 万", font=font(32, True), fill=hex_to_rgb(PALETTE["ink"]))
    y1, y2 = 395, 650
    for y, years, color, label in [
        (y1, "10 年", PALETTE["red"], "线性路径：时间很快溜走，未来暴露问题"),
        (y2, "1 年", PALETTE["green"], "压缩路径：时间被“放慢”，单位时间价值大幅提升"),
    ]:
        d.line((180, y, 1450, y), fill=hex_to_rgb(PALETTE["line"]), width=10)
        d.ellipse((150, y - 35, 220, y + 35), fill=hex_to_rgb(PALETTE["blue"]))
        d.text((166, y - 18), "1M", font=font(20, True), fill="white")
        d.ellipse((1415, y - 35, 1485, y + 35), fill=hex_to_rgb(color))
        d.text((1426, y - 18), "10M", font=font(18, True), fill="white")
        arrow(d, (235, y), (1400, y), hex_to_rgb(color), 8)
        d.text((1530, y - 45), years, font=font(42, True), fill=hex_to_rgb(color))
        draw_wrapped(d, (1530, y + 8), label, font(22), hex_to_rgb(PALETTE["muted"]), 220, 7)
    rounded_box(d, (135, 810, 1665, 990), hex_to_rgb("#FFFFFF"), hex_to_rgb(PALETTE["blue"]), 24, 4)
    draw_wrapped(
        d,
        (180, 850),
        "判断公式：目标距离越清楚，路径越短、杠杆越强、反馈越密，时间越“慢”。\n如果十年目标不会改变今天的日程，它就不是工具，只是愿望。",
        font(28, True),
        hex_to_rgb(PALETTE["ink"]),
        1440,
        12,
    )
    path = OUT_DIR / "03_speed.png"
    img.save(path, quality=95)
    return path


def deadline_diagram():
    img, d = canvas("图解三：极限截止期逼出关键路径", "长周期容纳臃肿；极短周期迫使你找到真正的杠杆点")
    funnel = [(170, 230), (1630, 230), (1300, 820), (500, 820)]
    d.polygon(funnel, fill=hex_to_rgb("#FFFFFF"), outline=hex_to_rgb(PALETTE["orange"]))
    for y, label, detail, color in [
        (310, "10 年目标", "方向感弱，容易延期、开会、膨胀任务", PALETTE["red"]),
        (455, "3 年以内", "未来开始影响现在：必须删减、聚焦、换路径", PALETTE["orange"]),
        (610, "90 天冲刺", "反馈更密，假设更快暴露", PALETTE["green"]),
        (755, "不可能期限", "只剩关键路径、关键人、关键约束", PALETTE["blue"]),
    ]:
        d.line((260, y, 1540, y), fill=hex_to_rgb(PALETTE["line"]), width=3)
        d.text((320, y - 42), label, font=font(31, True), fill=hex_to_rgb(color))
        draw_wrapped(d, (650, y - 40), detail, font(24), hex_to_rgb(PALETTE["muted"]), 760, 8)
    rounded_box(d, (210, 895, 1590, 1015), hex_to_rgb(PALETTE["pale_orange"]), hex_to_rgb(PALETTE["orange"]), 22, 3)
    draw_wrapped(d, (255, 925), "提问：如果必须把 10 年目标压缩到 3 年，再压缩到 90 天，哪些工作会立刻变得荒谬？哪些路径会突然变得必要？", font(27, True), hex_to_rgb(PALETTE["ink"]), 1280, 10)
    path = OUT_DIR / "04_deadlines.png"
    img.save(path, quality=95)
    return path


def duplication_diagram():
    img, d = canvas("图解四：复制时间 = 把个人努力变成杠杆系统", "不是做更多小时，而是让更多高价值时间为同一个目标叠加")
    center = (900, 560)
    d.ellipse((745, 405, 1055, 715), fill=hex_to_rgb("#FFFFFF"), outline=hex_to_rgb(PALETTE["blue"]), width=6)
    draw_wrapped(d, (790, 480), "创始人\n不再是瓶颈", font(32, True), hex_to_rgb(PALETTE["ink"]), 220, 10, "center")
    nodes = [
        ("Who", "找到已经拥有能力、网络和速度的人", 330, 250, PALETTE["pale_blue"], PALETTE["blue"]),
        ("团队", "把重复决策交给训练有素的人", 1250, 250, PALETTE["pale_green"], PALETTE["green"]),
        ("系统", "把最佳动作流程化、产品化、可复制化", 330, 770, PALETTE["pale_orange"], PALETTE["orange"]),
        ("伙伴", "借用他人的渠道、信任和资源", 1250, 770, PALETTE["pale_red"], PALETTE["red"]),
    ]
    for title, body, x, y, fill, outline in nodes:
        rounded_box(d, (x - 230, y - 95, x + 230, y + 95), hex_to_rgb(fill), hex_to_rgb(outline), 28, 4)
        d.text((x - 190, y - 60), title, font=font(30, True), fill=hex_to_rgb(PALETTE["ink"]))
        draw_wrapped(d, (x - 190, y - 10), body, font(22), hex_to_rgb(PALETTE["muted"]), 360, 8)
        arrow(d, (center[0] + (x - center[0]) * 0.23, center[1] + (y - center[1]) * 0.23), (center[0] + (x - center[0]) * 0.61, center[1] + (y - center[1]) * 0.61), hex_to_rgb(outline), 6)
    d.text((680, 880), "自查：我的时间现在被复制了多少次？", font=font(30, True), fill=hex_to_rgb(PALETTE["ink"]))
    path = OUT_DIR / "05_duplication.png"
    img.save(path, quality=95)
    return path


def past_diagram():
    img, d = canvas("图解五：过去是工具，不是陷阱", "用复盘提取价值，用未来重写意义，而不是用旧身份重复旧路径")
    left = (130, 275, 760, 825)
    right = (1040, 275, 1670, 825)
    rounded_box(d, left, hex_to_rgb(PALETTE["pale_red"]), hex_to_rgb(PALETTE["red"]), 32, 4)
    rounded_box(d, right, hex_to_rgb(PALETTE["pale_green"]), hex_to_rgb(PALETTE["green"]), 32, 4)
    d.text((185, 325), "过去成为陷阱", font=font(34, True), fill=hex_to_rgb(PALETTE["red"]))
    d.text((1095, 325), "过去成为燃料", font=font(34, True), fill=hex_to_rgb(PALETTE["green"]))
    draw_wrapped(d, (185, 395), "创伤 / 旧身份 / 沉没成本\n“我们一直这样做”\n重复同一错误\n用去年表现设定今年上限\n害怕看反馈", font(25), hex_to_rgb(PALETTE["ink"]), 500, 14)
    draw_wrapped(d, (1095, 395), "把生活当比赛录像\n诚实看结果\n找硬反馈和教练\n提炼可复用经验\n把过去重新解释为资产", font(25), hex_to_rgb(PALETTE["ink"]), 500, 14)
    arrow(d, (780, 550), (1015, 550), hex_to_rgb(PALETTE["blue"]), 8)
    d.text((815, 500), "重新框定", font=font(30, True), fill=hex_to_rgb(PALETTE["blue"]))
    rounded_box(d, (285, 895, 1515, 1010), hex_to_rgb("#FFFFFF"), hex_to_rgb(PALETTE["line"]), 22, 3)
    draw_wrapped(d, (330, 925), "复盘问题：过去 90 天，我在哪里变强了？哪里重复了旧错误？哪条经验现在可以被系统化、授权或删除？", font(27, True), hex_to_rgb(PALETTE["ink"]), 1135, 10)
    path = OUT_DIR / "06_past.png"
    img.save(path, quality=95)
    return path


def canvas_90_day():
    img, d = canvas("90 天应用画布：把“时间工具”落到业务动作", "每 90 天当作至少一年的成长压缩实验")
    cols = [
        ("未来", "90 天后必须不同的结果是什么？\n它为什么比当前路径大 10 倍？"),
        ("路径", "现有路径能否抵达？\n必须换平台、渠道、产品还是人？"),
        ("截止期", "哪些里程碑必须更短？\n每周要暴露什么真实反馈？"),
        ("复制", "谁能替我或替系统放大结果？\n哪些动作必须被流程化？"),
        ("复盘", "每周看哪张“比赛录像”？\n哪些错误绝不重复第二次？"),
    ]
    x0, y0, w, h, gap = 95, 230, 310, 640, 18
    colors = [PALETTE["pale_blue"], PALETTE["pale_green"], PALETTE["pale_orange"], PALETTE["pale_red"], "#EEE8F7"]
    outlines = [PALETTE["blue"], PALETTE["green"], PALETTE["orange"], PALETTE["red"], "#7A5FA6"]
    for i, (title, body) in enumerate(cols):
        x = x0 + i * (w + gap)
        rounded_box(d, (x, y0, x + w, y0 + h), hex_to_rgb(colors[i]), hex_to_rgb(outlines[i]), 24, 4)
        d.text((x + 30, y0 + 35), f"{i+1}. {title}", font=font(31, True), fill=hex_to_rgb(PALETTE["ink"]))
        draw_wrapped(d, (x + 30, y0 + 100), body, font(23), hex_to_rgb(PALETTE["muted"]), 245, 10)
        for j in range(5):
            yy = y0 + 285 + j * 62
            d.line((x + 35, yy, x + w - 35, yy), fill=hex_to_rgb("#C8D0D8"), width=2)
    rounded_box(d, (230, 925, 1570, 1025), hex_to_rgb("#FFFFFF"), hex_to_rgb(PALETTE["blue"]), 22, 3)
    draw_wrapped(d, (270, 955), "一句话原则：先让未来足够大，再让期限足够近，最后让路径、团队和复盘密度足够强。", font(28, True), hex_to_rgb(PALETTE["ink"]), 1260, 8)
    path = OUT_DIR / "07_90_day_canvas.png"
    img.save(path, quality=95)
    return path


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill.replace("#", ""))
    tc_pr.append(shd)


def set_cell_border(cell, color="D9DEE5"):
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        tag = OxmlElement(f"w:{edge}")
        tag.set(qn("w:val"), "single")
        tag.set(qn("w:sz"), "6")
        tag.set(qn("w:space"), "0")
        tag.set(qn("w:color"), color)
        borders.append(tag)
    tc_pr.append(borders)


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def style_run(run, size=10.5, bold=False, color="172033"):
    run.font.name = "Microsoft YaHei"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor.from_string(color)


def add_para(doc, text="", style=None, size=10.5, bold=False, color="172033", align=None):
    p = doc.add_paragraph(style=style)
    if align:
        p.alignment = align
    r = p.add_run(text)
    style_run(r, size=size, bold=bold, color=color)
    return p


def add_bullets(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        r = p.add_run(item)
        style_run(r, size=10.5)
        p.paragraph_format.space_after = Pt(4)


def add_section_title(doc, title, kicker=None):
    if kicker:
        add_para(doc, kicker, size=9.5, bold=True, color="2E6F95")
    add_para(doc, title, style="Heading 1", size=18, bold=True, color="172033")


def add_image(doc, path):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(path), width=Inches(7.05))


def add_table(doc, headers, rows):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    hdr = table.rows[0]
    set_repeat_table_header(hdr)
    for i, text in enumerate(headers):
        cell = hdr.cells[i]
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        set_cell_shading(cell, "E8F2F7")
        set_cell_border(cell)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(text)
        style_run(r, size=9.5, bold=True, color="172033")
    for row in rows:
        cells = table.add_row().cells
        for i, text in enumerate(row):
            cell = cells[i]
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            set_cell_border(cell)
            p = cell.paragraphs[0]
            r = p.add_run(text)
            style_run(r, size=9.3, color="172033")
    doc.add_paragraph()
    return table


def build_doc(paths):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(1.55)
    sec.bottom_margin = Cm(1.35)
    sec.left_margin = Cm(1.45)
    sec.right_margin = Cm(1.45)

    styles = doc.styles
    for name in ["Normal", "List Bullet"]:
        styles[name].font.name = "Microsoft YaHei"
        styles[name]._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
        styles[name].font.size = Pt(10.5)
    for name in ["Heading 1", "Heading 2"]:
        styles[name].font.name = "Microsoft YaHei"
        styles[name]._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
        styles[name].font.color.rgb = RGBColor.from_string("172033")

    header = sec.header.paragraphs[0]
    header.text = "Time is a Tool 图解版"
    header.runs[0].font.name = "Microsoft YaHei"
    header.runs[0]._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    header.runs[0].font.size = Pt(9)
    header.runs[0].font.color.rgb = RGBColor.from_string("5F6B7A")
    footer = sec.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    footer.text = "图解整理"
    footer.runs[0].font.name = "Microsoft YaHei"
    footer.runs[0]._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    footer.runs[0].font.size = Pt(9)
    footer.runs[0].font.color.rgb = RGBColor.from_string("5F6B7A")

    add_para(doc, "Time is a Tool", size=26, bold=True, color="172033", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_para(doc, "详细图解版：用未来、期限、杠杆与复盘重新设计时间", size=13, color="5F6B7A", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_para(doc, "基于原文档内容重新整理为中文图解结构，适合快速复盘、团队讨论与 90 天行动规划。", size=10.5, color="5F6B7A", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_image(doc, paths[0])

    add_section_title(doc, "一页读懂：这本书的时间观", "核心框架")
    add_bullets(
        doc,
        [
            "时间不是中性的钟表刻度，而是由目标距离、路径质量、杠杆程度和反馈密度共同决定的价值单位。",
            "未来是最强工具：足够大的未来会过滤现在，让你更快看清信号、噪音、关键路径和关键人。",
            "过去也有价值，但只能被用来复盘、提炼和重构意义；一旦过去决定身份和上限，它就从工具变成陷阱。",
            "规模化的关键不是更忙，而是压缩时间、复制时间、减少重复错误，并不断把现在交给更大的未来重新设计。",
        ],
    )
    add_table(
        doc,
        ["章节", "核心图解", "关键问题", "行动含义"],
        [
            ["1 未来过滤现在", "未来 → 过滤器 → 今日选择", "这个未来是否足够大，能改变我今天的日程？", "用目标筛掉低杠杆路径。"],
            ["2 时间速度", "目标距离 / 完成时间", "我是否能用更短路径覆盖同一距离？", "用路径创新提高单位时间价值。"],
            ["3 极限截止期", "长周期 → 压缩 → 关键路径", "如果期限缩短 10 倍，哪些动作必须被删除？", "用短期限逼出焦点。"],
            ["4 复制时间", "创始人 → Who / 团队 / 系统 / 伙伴", "我在哪里还是瓶颈？", "用人和系统叠加时间。"],
            ["5 掌控过去", "过去陷阱 → 重新框定 → 过去燃料", "我是否在重复旧错误？", "用复盘提升未来速度。"],
        ],
    )
    add_para(doc, "建议阅读顺序", style="Heading 2", size=13, bold=True)
    add_bullets(
        doc,
        [
            "先看总览图，建立五个工具之间的关系：未来定方向，期限压路径，复制放大结果，复盘提高下一轮速度。",
            "再按章节图逐张阅读，每张图只抓一个核心动作，避免把整本书理解成抽象理念。",
            "最后填写 90 天应用画布，把概念转成具体目标、路径假设、截止期、复制动作和复盘机制。",
            "团队使用时，可以把每张图作为一次 20 分钟讨论题：先看图，再回答复盘问题，最后确定一项本周动作。",
        ],
    )

    chapter_blocks = [
        (
            "图解 1：未来过滤现在",
            paths[1],
            [
                "原文的核心心理模型是：人不是客观地看世界，而是通过“未来目标”形成框架，再由框架决定看见什么。",
                "目标越高、越近、越具体，越能把复杂变简单，把模糊变清晰，把停滞变成行动。",
                "“从目标出发”不同于“向目标努力”：前者要求今天就按未来身份做选择，后者往往只是延长现状。",
            ],
            ["我的未来身份是什么？", "哪些承诺与这个身份冲突？", "哪条路径最可能让我跨越 10 倍距离？"],
        ),
        (
            "图解 2：时间速度",
            paths[2],
            [
                "书中把时间理解为“在给定时间内覆盖的距离”。同样从 100 万到 1000 万，1 年完成和 10 年完成代表完全不同的时间速度。",
                "时间会促进你，也会暴露你：如果成长太慢，十年后你会被旧路径的结果暴露。",
                "慢时间不是拖延，而是高价值密度：你在短周期内完成了过去需要多年才能完成的成长。",
            ],
            ["我真正要覆盖的距离是什么？", "当前路径的速度是多少？", "哪种路径能让同一目标提前 10 倍发生？"],
        ),
        (
            "图解 3：极限截止期",
            paths[3],
            [
                "极限截止期的作用不是制造焦虑，而是让噪音、无效会议、低价值任务和伪复杂无法继续隐藏。",
                "原文强调：如果期限太长，它很可能是错的。超过三年的未来通常难以有效塑造今天。",
                "不可能的期限迫使你找到 crux：少数真正决定结果的约束、路径或杠杆。",
            ],
            ["如果期限缩短到 90 天，我会删掉什么？", "哪些动作只是因为时间太长才显得合理？", "真正的约束是哪一个？"],
        ),
        (
            "图解 4：复制时间",
            paths[4],
            [
                "复制时间不是简单招聘，而是让他人的能力、网络、资源、信任和系统为同一未来服务。",
                "创始人常常是增长瓶颈；一旦所有关键动作都依赖本人，时间就无法叠加。",
                "高杠杆的 Who、流程、伙伴和产品形态，可以让一年承载过去数十年的结果。",
            ],
            ["我在哪些决策和交付上仍是瓶颈？", "谁已经拥有我缺少的速度？", "哪些动作可以被系统化或产品化？"],
        ),
        (
            "图解 5：掌控过去",
            paths[5],
            [
                "过去不是固定事实，而是会被现在不断重构的意义系统。它可以成为燃料，也可以成为身份牢笼。",
                "原文把复盘称为“看比赛录像”：诚实看结果、找反馈、提炼经验，并停止重复同一错误。",
                "过去最好的用途不是证明自己没错，而是帮助未来更快变强。",
            ],
            ["过去 90 天最大的可复用经验是什么？", "我重复了哪个错误？", "我需要谁给我更硬的反馈？"],
        ),
    ]

    for title, image_path, notes, questions in chapter_blocks:
        doc.add_page_break()
        add_section_title(doc, title, "章节图解")
        add_image(doc, image_path)
        add_para(doc, "读图要点", style="Heading 2", size=13, bold=True)
        add_bullets(doc, notes)
        add_para(doc, "复盘问题", style="Heading 2", size=13, bold=True)
        add_bullets(doc, questions)

    doc.add_page_break()
    add_section_title(doc, "90 天应用画布", "行动工具")
    add_image(doc, paths[6])
    add_para(doc, "使用方式", style="Heading 2", size=13, bold=True)
    add_bullets(
        doc,
        [
            "每 90 天先定义一个足以改变今天行为的未来结果，不要先从现有资源推算。",
            "把目标拆成路径假设、期限假设、复制假设和复盘假设，每周用真实结果更新。",
            "如果某个动作连续两周没有推动目标距离，就删除、授权、系统化或更换路径。",
        ],
    )
    add_table(
        doc,
        ["每周复盘栏", "要填写的内容"],
        [
            ["未来", "90 天目标是否仍足够大、足够清楚、足够影响今天？"],
            ["路径", "本周哪条路径被验证有效？哪条路径应停止？"],
            ["期限", "哪个里程碑需要更短、更具体、更可见？"],
            ["复制", "本周新增了哪一个 Who、流程、模板、渠道或伙伴？"],
            ["过去", "本周看到了哪个重复错误？下周如何确保不再重复？"],
        ],
    )

    doc.save(DOCX_OUT)


if __name__ == "__main__":
    diagrams = [
        overview_diagram(),
        future_filter_diagram(),
        speed_diagram(),
        deadline_diagram(),
        duplication_diagram(),
        past_diagram(),
        canvas_90_day(),
    ]
    build_doc(diagrams)
    print(DOCX_OUT)
