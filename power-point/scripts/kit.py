"""Styled, editable PowerPoint building blocks on python-pptx. Units: inches on a 13.333 x 7.5 slide.

Style values live in one place: the ```json block of skills/<style>/SKILL.md.
"""
import json
import re
import unicodedata
from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.enum.dml import MSO_THEME_COLOR as T
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from pptx.util import Inches, Pt

SKILLS = Path(__file__).resolve().parent.parent / "skills"
W, H, MARGIN = 13.333, 7.5, 0.7
ROLES = {"bg": T.BACKGROUND_1, "text": T.TEXT_1, "surface": T.BACKGROUND_2, "muted": T.TEXT_2,
         "primary": T.ACCENT_1, "secondary": T.ACCENT_2, "accent": T.ACCENT_3}
ALIGN = {"left": PP_ALIGN.LEFT, "center": PP_ALIGN.CENTER, "right": PP_ALIGN.RIGHT}
ANCHOR = {"top": MSO_ANCHOR.TOP, "middle": MSO_ANCHOR.MIDDLE, "bottom": MSO_ANCHOR.BOTTOM}
# A digit after an optional sign and currency symbol: 5, -$5, $-5, (¥5)
NUMERIC = re.compile(r"[-−+±<>~(]?[$¢-¥฿\u20a0-\u20cf]?[-−]?\d")
CHARTS = {"column": XL_CHART_TYPE.COLUMN_CLUSTERED, "bar": XL_CHART_TYPE.BAR_CLUSTERED,
          "line": XL_CHART_TYPE.LINE, "stacked": XL_CHART_TYPE.COLUMN_STACKED,
          "doughnut": XL_CHART_TYPE.DOUGHNUT}


def styles():
    return sorted(p.parent.name for p in SKILLS.glob("*/SKILL.md") if "```json" in p.read_text("utf-8"))


def load_style(name):
    if name not in styles():
        raise ValueError(f"unknown style {name!r}; have: {', '.join(styles())}")
    return json.loads(re.search(r"```json\n(.*?)```", (SKILLS / name / "SKILL.md").read_text("utf-8"), re.S)[1])


def contrast(a, b):
    def lum(h):
        ch = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        r, g, b = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in ch]
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


class Deck:
    def __init__(self, style, **overrides):
        """overrides replace style values, e.g. Deck("sky-saas", primary="0F766E")."""
        self.st = st = {**load_style(style), **overrides}
        self.prs = Presentation()
        self._setup_theme()
        self._setup_master()

    # --- setup -------------------------------------------------------------
    def _setup_theme(self):
        st, master = self.st, self.prs.slide_master
        dark = contrast(st["bg"], "FFFFFF") > contrast(st["bg"], "000000")
        slots = {"dk1": "text", "lt1": "bg", "dk2": "muted", "lt2": "surface"}
        if dark:
            slots = {"dk1": "bg", "lt1": "text", "dk2": "surface", "lt2": "muted"}
            for k, v in {"bg1": "dk1", "tx1": "lt1", "bg2": "dk2", "tx2": "lt2"}.items():
                master._element.find(qn("p:clrMap")).set(k, v)
        slots.update(accent1="primary", accent2="secondary", accent3="accent", accent4="muted",
                     accent5="primary", accent6="secondary", hlink="secondary", folHlink="muted")
        part = next(r.target_part for r in master.part.rels.values() if r.reltype.endswith("/theme"))
        root = etree.fromstring(part.blob)
        for slot, role in slots.items():
            el = root.find(f".//{qn('a:' + slot)}")
            for child in list(el):
                el.remove(child)
            etree.SubElement(el, qn("a:srgbClr"), val=st[role])
        for tag, key in (("majorFont", "head"), ("minorFont", "body")):
            font = root.find(f".//{qn('a:' + tag)}")
            font.find(qn("a:latin")).set("typeface", st[key])
            font.find(qn("a:cs")).set("typeface", "Tahoma")  # Thai and other complex scripts; on Mac and Windows
            for f in font.findall(qn("a:font")):
                if f.get("script") == "Thai":
                    f.set("typeface", "Tahoma")
        part._blob = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)

    def _setup_master(self):
        prs, st, master = self.prs, self.st, self.prs.slide_master
        scale = Inches(W) / prs.slide_width  # default template is 4:3
        prs.slide_width, prs.slide_height = Inches(W), Inches(H)
        for layout in list(prs.slide_layouts):
            if layout.name not in ("Title Only", "Blank"):
                prs.slide_layouts.remove(layout)
        for holder in [master, *prs.slide_layouts]:
            for sh in holder.placeholders:
                if sh._element.spPr.find(qn("a:xfrm")) is not None:
                    sh.left, sh.width = int(sh.left * scale), int(sh.width * scale)
        title = next(p for p in master.placeholders if p.placeholder_format.type == 1)
        title.left, title.top, title.width, title.height = map(Inches, (MARGIN, 0.45, W - 2 * MARGIN, 0.95))
        title.text_frame.vertical_anchor = MSO_ANCHOR.BOTTOM
        title.text_frame.margin_left = 0  # line up with the rule and the content below
        lvl = master._element.find(f".//{qn('p:titleStyle')}/{qn('a:lvl1pPr')}")
        lvl.set("algn", "l")
        lvl.find(qn("a:defRPr")).set("sz", str(st["title_size"] * 100))
        lvl.find(qn("a:defRPr")).set("b", "1")
        self._background(master, "bg")
        self.layout = next(x for x in prs.slide_layouts if x.name == "Title Only")

    def _background(self, slide, role):
        fill = slide.background.fill
        if role == "bg" and "bg_to" in self.st:
            fill.gradient()
            fill.gradient_angle = 330
            for stop, hexv in zip(fill.gradient_stops, (self.st["bg"], self.st["bg_to"])):
                stop.color.rgb = RGBColor.from_string(hexv)
        else:
            fill.solid()
            fill.fore_color.theme_color = ROLES[role]

    def ink(self, on):
        """The readable text role on a given fill role."""
        return max(("text", "bg"), key=lambda r: contrast(self.st[r], self.st[on]))

    # --- slides ------------------------------------------------------------
    def slide(self, title, notes=None):
        s = self._new(title, notes)
        rule = self.st["rule"]
        if rule:
            self.rect(s, MARGIN, 1.47, rule.get("w") or W - 2 * MARGIN, rule["h"], rule["color"], name="decor")
        box = self.text(s, "", W - MARGIN - 1, 6.98, 1, 0.3, size=10, color="muted", align="right", name="slide number")
        p = box.text_frame.paragraphs[0]
        p._p.insert(1, parse_xml(
            f'<a:fld {nsdecls("a")} id="{{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}}" type="slidenum"><a:rPr lang="en-US" sz="1000">'
            f'<a:solidFill><a:schemeClr val="tx2"/></a:solidFill></a:rPr><a:t>{len(self.prs.slides)}</a:t></a:fld>'))
        return s

    def cover(self, title, subtitle="", notes=None):
        """Title, section or closing slide."""
        s = self._new(title, notes, cover=True)
        on = self.st["cover_bg"]
        t = s.shapes.title
        t.left, t.top, t.width, t.height = map(Inches, (1.0, 1.7, 10.6, 2.5))
        self._style_runs(t.text_frame, self.st["cover_size"], self.ink(on), True)
        self.rect(s, 1.0, 4.42, 0.9, 0.06, "accent" if contrast(self.st["accent"], self.st[on]) > 1.6 else self.ink(on), name="decor")
        if subtitle:
            self.text(s, subtitle, 1.0, 4.7, 10.6, 1.0, size=20, color=self.ink(on))
        return s

    def _new(self, title, notes, cover=False):
        s = self.prs.slides.add_slide(self.layout)
        s.shapes.title.text = title
        if cover:
            self._background(s, self.st["cover_bg"])
        if self.st["decor"] == "blobs":
            for x, y, d, color in ((10.6, -1.7, 4.2, "secondary"), (-1.6, 5.4, 3.6, "accent")):
                self._alpha(self._shape(s, MSO_SHAPE.OVAL, x, y, d, d, color, "decor"), 0.55 if cover else 0.13)
        if notes:
            s.notes_slide.notes_text_frame.text = notes
        return s

    # --- blocks ------------------------------------------------------------
    def _shape(self, s, kind, x, y, w, h, fill, name=None):
        sh = s.shapes.add_shape(kind, *map(Inches, (x, y, w, h)))
        sh.shadow.inherit = False
        sh.line.fill.background()
        sh.fill.solid()
        sh.fill.fore_color.theme_color = ROLES[fill]
        if name:
            sh.name = name
        if name == "decor":
            nv = sh._element.nvSpPr.cNvPr
            nv.append(parse_xml(  # screen readers skip it
                f'<a:extLst {nsdecls("a")}><a:ext uri="{{C183D7F6-B498-43B3-948B-1728B52AA6E4}}"><adec:decorative '
                'xmlns:adec="http://schemas.microsoft.com/office/drawing/2017/decorative" val="1"/></a:ext></a:extLst>'))
        return sh

    @staticmethod
    def _alpha(sh, a):
        clr = sh._element.spPr.find(qn("a:solidFill"))[0]
        etree.SubElement(clr, qn("a:alpha"), val=str(int(a * 100000)))

    def rect(self, s, x, y, w, h, fill="primary", radius=0, name=None):
        """radius in px at 96 dpi; use a big number for a pill."""
        sh = self._shape(s, MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE, x, y, w, h, fill, name)
        if radius:
            sh.adjustments[0] = min(0.5, radius / 96 / min(w, h))
        return sh

    def text(self, s, text, x, y, w, h, size=16, color="text", bold=False, align="left", anchor="top", head=False, name=None):
        """text: a string or a list of paragraphs; a paragraph starting "- " becomes a real bullet."""
        box = s.shapes.add_textbox(*map(Inches, (x, y, w, h)))
        if name:
            box.name = name
        tf = box.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        self._fill_text(tf, text, size, color, bold, align, anchor, head)
        return box

    def card(self, s, x, y, w, h, title="", body="", fill="surface", size=14, align="left", anchor="top"):
        """A panel in the style's card shape. Title and body live inside it, so it moves as one."""
        c = self.st["card"]
        sh = self.rect(s, x, y, w, h, fill, c["radius"])
        if fill == "surface" and "surface_alpha" in self.st:
            self._alpha(sh, self.st["surface_alpha"])
        if c.get("border"):
            sh.line.color.theme_color = ROLES[c["border"]]
            sh.line.width = Pt(0.75)
        if c.get("shadow"):
            sh._element.spPr.find(qn("a:effectLst")).append(parse_xml(
                f'<a:outerShdw {nsdecls("a")} blurRad="190500" dist="50800" dir="5400000" algn="t" rotWithShape="0">'
                '<a:schemeClr val="accent1"><a:alpha val="16000"/></a:schemeClr></a:outerShdw>'))
        if c.get("top"):
            self.rect(s, x, y, w, 0.03, c["top"], name="decor")
        if c.get("dots") and fill == "surface":
            for dx, dy in ((w - 0.27, 0.15), (0.15, h - 0.27)):
                self._alpha(self._shape(s, MSO_SHAPE.OVAL, x + dx, y + dy, 0.12, 0.12, "accent", "decor"), 0.6)
        ink = self.ink(fill)
        tf = sh.text_frame
        tf.margin_left = tf.margin_right = Inches(0.28)
        tf.margin_top = tf.margin_bottom = Inches(0.24)
        self._fill_text(tf, body, size, ink, False, align, anchor, False, lead=title)
        return sh

    def pill(self, s, text, x, y, w, h=0.34, fill="primary"):
        sh = self.rect(s, x, y, w, h, fill, 999 if self.st["card"]["radius"] else 0)
        tf = sh.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        self._fill_text(tf, text, 12, self.ink(fill), True, "center", "middle", False)
        return sh

    def table(self, s, rows, x, y, w, row_h=0.45, col_w=None, size=14):
        """rows[0] is the header. Columns whose body cells all start with a number or amount are right-aligned."""
        gf = s.shapes.add_table(len(rows), len(rows[0]), *map(Inches, (x, y, w, row_h * len(rows))))
        tbl = gf.table
        tbl.horz_banding = False
        gf._element.find(f".//{qn('a:tableStyleId')}").text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"  # no style, no grid
        for i, cw in enumerate(col_w or []):
            tbl.columns[i].width = Inches(cw)
        numeric = [all(NUMERIC.match(str(r[c])) for r in rows[1:]) for c in range(len(rows[0]))]
        for r, row in enumerate(rows):
            for c, val in enumerate(row):
                cell = tbl.cell(r, c)
                cell.margin_top = cell.margin_bottom = Inches(0.04)
                self._fill_text(cell.text_frame, str(val), size, self.ink("primary") if r == 0 else "text", r == 0,
                                "right" if numeric[c] else "left", None, False)
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                if r == 0:
                    cell.fill.solid()
                    cell.fill.fore_color.theme_color = ROLES["primary"]
                else:
                    cell._tc.get_or_add_tcPr().append(parse_xml(
                        f'<a:lnB {nsdecls("a")} w="6350"><a:solidFill><a:schemeClr val="tx2"><a:alpha val="45000"/></a:schemeClr>'
                        '</a:solidFill></a:lnB>'))
        return gf

    def chart(self, s, kind, categories, series, x, y, w, h, labels=True, number_format="General"):
        """Native, editable chart. kind: column, bar, line, stacked, doughnut. series: {name: values}."""
        data = CategoryChartData(number_format=number_format)
        data.categories = categories
        for name, vals in series.items():
            data.add_series(name, vals)
        gf = s.shapes.add_chart(CHARTS[kind], *map(Inches, (x, y, w, h)), data)
        ch = gf.chart
        ch.font.size = Pt(12)
        ch.font.color.theme_color = ROLES["text"]
        ch.has_title = False
        ch.has_legend = len(series) > 1 or kind == "doughnut"
        if ch.has_legend:
            ch.legend.position, ch.legend.include_in_layout = XL_LEGEND_POSITION.BOTTOM, False
        colors = ["primary", "secondary", "accent", "muted"]
        plot = ch.plots[0]
        if kind == "doughnut":
            for i in range(len(categories)):
                f = plot.series[0].points[i].format.fill
                f.solid()
                f.fore_color.theme_color = ROLES[colors[i % 4]]
        else:
            for i, ser in enumerate(plot.series):
                f = ser.format.line if kind == "line" else ser.format
                f.fill.solid()
                f.fill.fore_color.theme_color = ROLES[colors[i % 4]]
                if kind == "line":
                    ser.smooth, f.width = False, Pt(2.5)
            if kind != "line":
                plot.gap_width = 60
            ch.value_axis.has_major_gridlines = False
            ch.value_axis.visible = not labels
            if kind == "bar":
                ch.category_axis.reverse_order = True  # first category on top, as listed
            ch.category_axis.format.line.color.theme_color = ROLES["muted"]
        if labels:
            plot.has_data_labels = True
            dl = plot.data_labels
            dl.font.size, dl.number_format, dl.number_format_is_linked = Pt(12), number_format, False
            dl.font.color.theme_color = ROLES["text"]
            dl.show_value = True
            # Labels that sit on a fill need the ink that reads on that fill.
            if kind == "stacked":
                on_fill = [ser.data_labels for ser in plot.series]
            elif kind == "doughnut":
                on_fill = [plot.series[0].points[i].data_label for i in range(len(categories))]
            else:
                on_fill = []
            for i, lab in enumerate(on_fill):
                lab.font.size = Pt(12)
                lab.font.color.theme_color = ROLES[self.ink(colors[i % 4])]
                if kind == "stacked":
                    lab.show_value, lab.number_format, lab.number_format_is_linked = True, number_format, False
        return gf

    def picture(self, s, path, x, y, w, alt):
        pic = s.shapes.add_picture(str(path), Inches(x), Inches(y), Inches(w))
        pic._element.nvPicPr.cNvPr.set("descr", alt)
        return pic

    # --- text --------------------------------------------------------------
    def _fill_text(self, tf, text, size, color, bold, align, anchor, head, lead=""):
        tf.word_wrap = True
        if anchor:
            tf.vertical_anchor = ANCHOR[anchor]
        paras = [text] if isinstance(text, str) else list(text)
        items = ([(lead, size + 3, True, True)] if lead else []) + [(t, size, bold, head) for t in paras if t or not lead]
        for i, (t, sz, b, hd) in enumerate(items):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = ALIGN[align]
            if i:
                p.space_before = Pt(6)
            if t.startswith("- "):
                t = t[2:]
                pPr = p._p.get_or_add_pPr()
                pPr.set("marL", "228600")
                pPr.set("indent", "-228600")
                pPr.append(parse_xml(f'<a:buFont {nsdecls("a")} typeface="Arial"/>'))
                pPr.append(parse_xml(f'<a:buChar {nsdecls("a")} char="&#8226;"/>'))
            p.text = t
            for r in p.runs:
                self._run(r, sz, color, b, hd)

    def _style_runs(self, tf, size, color, bold):
        for p in tf.paragraphs:
            for r in p.runs:
                self._run(r, size, color, bold, False)

    @staticmethod
    def _run(r, size, color, bold, head):
        r.font.size, r.font.bold = Pt(size), bold
        r.font.color.theme_color = ROLES[color]
        if head:
            rPr = r._r.get_or_add_rPr()
            for tag, face in (("a:latin", "+mj-lt"), ("a:cs", "+mj-cs")):
                rPr.append(parse_xml(f'<{tag} {nsdecls("a")} typeface="{face}"/>'))

    # --- checks ------------------------------------------------------------
    def check(self):
        """Estimated problems: off-slide, overflowing or overlapping blocks, small text. Rendering is still the real test."""
        out = []
        for n, s in enumerate(self.prs.slides, 1):
            boxes = []
            for sh in s.shapes:
                if sh.name == "decor":
                    continue
                x, y, w, h = (v / 914400 for v in (sh.left, sh.top, sh.width, sh.height))
                label = f"slide {n}: {sh.name!r}"
                if x < -0.01 or y < -0.01 or x + w > W + 0.01 or y + h > H + 0.01:
                    out.append(f"{label} runs off the slide")
                boxes.append((sh.name, x, y, x + w, y + h))
                if not sh.has_text_frame or sh.name == "slide number":
                    continue
                tf = sh.text_frame
                need, sizes = self._text_height(sh, tf, w)
                if need > h + 0.05:
                    out.append(f"{label} text needs ~{need:.2f}in, has {h:.2f}in: {tf.text[:40]!r}")
                if sizes and min(sizes) < 12:
                    out.append(f"{label} has text under 12pt")
            for i, a in enumerate(boxes):
                for b in boxes[i + 1:]:
                    dx, dy = min(a[3], b[3]) - max(a[1], b[1]), min(a[4], b[4]) - max(a[2], b[2])
                    inside = (a[1] <= b[1] and a[2] <= b[2] and a[3] >= b[3] and a[4] >= b[4])
                    if dx > 0.02 and dy > 0.02 and not inside:
                        out.append(f"slide {n}: {a[0]!r} overlaps {b[0]!r}")
        return out

    def _text_height(self, sh, tf, w):
        pad = (tf.margin_top + tf.margin_bottom) / 914400
        width = w - (tf.margin_left + tf.margin_right) / 914400
        need, sizes = pad, []
        for p in tf.paragraphs:
            size = next((r.font.size.pt for r in p.runs if r.font.size), self.st["title_size"])
            chars = [c for c in p.text if unicodedata.category(c) != "Mn"]  # Thai vowels above/below take no width
            # shortcut: average glyph width, not font metrics; move to PIL font metrics if warnings prove wrong often
            ems = sum(1.0 if unicodedata.east_asian_width(c) in "WF" else 0.5 for c in chars)
            lines = max(1, -(-ems * size / 72 // width))
            need += lines * size * 1.2 / 72 + (p.space_before.pt / 72 if p.space_before else 0)
            if chars:
                sizes.append(size)
        return need, sizes

    def save(self, path):
        self.prs.save(str(path))
        for w in self.check():
            print("CHECK", w)
        print("saved", path)
