#!/usr/bin/env python3
"""
Render a syllabus JSON (see references/data-schema.md) into a Word document,
embed the JSON inside the .docx for later updates, and optionally write a
course-leader report (markdown).

Usage:
  python build_syllabus.py data.json out.docx [--framework F.json]
         [--template T.docx] [--letterhead L.docx] [--report report.md]

Nothing institutional is built in:
- Layout: the institution's own .docx template (--template; its styles, page
  setup and headers/footers are used, its body text is discarded), or a neutral
  default document when there is none.
- Letterhead: optional (--letterhead); page size, margins and header/footer
  artwork are copied from it onto every page.
- Framework: the competency framework the course leader supplied
  (--framework, or "framework" in the data; references/framework-schema.md).
- Wording: every heading and label is English by default and can be replaced
  in "layout" (other languages, the institution's own section names); "rtl"
  direction is supported.
"""
import argparse, base64, json, os, re, sys, zipfile
from datetime import date

import docx
from docx.enum.text import WD_COLOR_INDEX
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Twips

HERE = os.path.dirname(os.path.abspath(__file__))
NS_DATA = "urn:skills-without-borders:syllabus-builder"

# ------------------------------------------------------------- framework ----
FW = {"top": "EPA", "top_plural": "EPAs", "sub": "sub-EPA", "sub_plural": "sub-EPAs",
      "comp": "Competency", "comp_plural": "Competencies", "comp_short": "C",
      "level": "Level", "level_plural": "Levels", "present": False, "has_top": False, "has_comp": False}
EPAS, SUB_EPAS, SUB_PARENT, COMPETENCIES, LEVELS = {}, {}, {}, {}, {}


def _plural(w):
    if re.search(r"[^aeiou]y$", w, re.I):
        return w[:-1] + "ies"
    return w + ("es" if re.search(r"(s|x|ch|sh)$", w) else "s")


def load_framework(fw):
    """Fill the lookup tables from a framework object. Ids are compared as strings."""
    for t in (EPAS, SUB_EPAS, SUB_PARENT, COMPETENCIES, LEVELS):
        t.clear()
    FW.update(present=False, has_top=False, has_comp=False)
    if not fw:
        return
    lab = fw.get("labels", {})
    for k, key, dflt in (("top", "top", "EPA"), ("sub", "sub", "sub-EPA"),
                         ("competency", "comp", "Competency"), ("level", "level", "Level")):
        FW[key] = lab.get(k, dflt)
        FW[key + "_plural"] = lab.get(k + "_plural", _plural(FW[key]))
    FW["comp_short"] = lab.get("competency_short", "C")
    for e in fw.get("epas", []) or []:
        EPAS[str(e["id"])] = e.get("title", "")
        for sub in e.get("sub", []) or []:
            SUB_EPAS[str(sub["id"])] = sub.get("title", "")
            SUB_PARENT[str(sub["id"])] = str(e["id"])
    for c in fw.get("competencies", []) or []:
        COMPETENCIES[str(c["id"])] = c.get("name", "")
    for lv in fw.get("levels", []) or []:
        LEVELS[str(lv["id"])] = lv.get("label", "")
    FW.update(present=True, has_top=bool(EPAS), has_comp=bool(COMPETENCIES))


def _sortkey(x):
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", str(x))]


# ---------------------------------------------------------------- labels ----
# Every visible word the script writes itself. layout.labels in the data can
# replace any of them (translation, or the institution's own section names).
# {top}, {top_plural}, {sub_plural_cap}, {comp_plural}, {level} are filled from
# the framework's labels.
T = {
    'desc': 'Course description',
    'gen': 'General information',
    'sched': 'Schedule of learner activities',
    'mat': 'Course materials and resources',
    'obj': 'Learning objectives and competencies',
    'grade': 'Assessment and grading',
    'ai': 'Use of AI in preparing this syllabus',
    'credits': 'Credits / units',
    'meetings': 'Meeting days and times',
    'director': 'Course director',
    'admin': 'Course administrator',
    'instructors': 'Other instructors',
    'location': 'Location',
    'activities': 'Course activities:',
    'other': 'Other responsibilities and assignments:',
    'reading': 'Reading list:',
    'methods': 'Teaching methods:',
    'tools': 'Digital tools:',
    'ai_policy': 'Use of AI tools in this course:',
    'comp': '{comp_plural} developed in this course:',
    'lo': 'After this course, learners will be able to:',
    'epa': '{top_plural} and milestones for the end of the course:',
    'epa_table': '{top} map for this course',
    'gtype': 'Grading type',
    'forms': 'Assessment forms:',
    'feedback': 'Opportunities for feedback:',
    'criteria': 'Grading criteria:',
    'tbd': 'TO BE COMPLETED',
    'tbd_short': 'TBD',
    'legend_levels': '{level} = expected level at the end of this course ({levels}). ',
    'legend': 'Evidence = performed and observed or assessed. Practice = performed, not yet assessed.',
    'planned': 'planned',
    'practice': 'practice',
    'evidence': 'evidence',
    'milestone': 'Milestone',
    'sched_cols': ['Date', 'Time', 'Location', 'Activity / topic', 'Format', '{top_plural}'],
    'epa_cols': ['{top}', '{sub_plural_cap}', 'Course activities', 'Evidence', '{level}'],
    # placeholder descriptions (what is missing)
    'need_title': 'course title', 'need_year': 'year/semester',
    'need_desc': 'course description (1 paragraph)', 'need_credits': 'number of credits',
    'need_meetings': 'meeting days and times', 'need_director': 'name and contact',
    'need_admin': "name and contact, or 'not applicable'",
    'need_instructors': 'names, each identified by role', 'need_location': 'location',
    'need_sched': 'day, time and location of all course activities',
    'need_other': 'presentations, papers, online modules, assignments and due dates',
    'need_reading': 'reading list with chapters/pages or URLs',
    'need_methods': 'teaching methods and how each is used',
    'need_tools': 'digital tools used in the course',
    'need_comp': 'competencies developed', 'need_lo': '3-5 learning objectives',
    'need_epa': '{top_plural} and milestones (requires course activities)',
    'need_framework': 'competency framework not supplied, so no map yet',
    'need_activities': 'activities', 'need_evidence': 'evidence artifact',
    'need_gtype': 'grading type (e.g. pass/fail)', 'need_forms': 'assessment forms',
    'need_feedback': 'when and how learners receive feedback',
    'need_criteria': 'grading criteria and minimum pass requirements',
}
SECTIONS = ["desc", "gen", "sched", "mat", "obj", "grade"]


# --------------------------------------------------------------- renderer ----
class R:
    """Writes paragraphs and tables with the document's own styles."""

    def __init__(self, doc, text_width, layout):
        self.doc, self.text_width = doc, text_width
        self.body = doc.element.body
        self.labels = dict(T, **(layout.get("labels") or {}))
        self.labels.update(layout.get("headings") or {})
        self.rtl = layout.get("direction") == "rtl"
        self.warnings = []
        names = {s.name for s in doc.styles}
        pick = lambda *c: next((n for n in c if n in names), None)
        self.s_title = pick("Title", "Heading 1")
        self.s_head = pick("Heading 1", "Heading 2")
        self.s_body = pick("Normal")
        self.s_b0 = pick("List Bullet")
        self.s_b1 = pick("List Bullet 2", "List Bullet")

    def t(self, key):
        v = self.labels[key]
        f = dict(FW, sub_plural_cap=FW["sub_plural"][:1].upper() + FW["sub_plural"][1:])
        return [x.format(**f) for x in v] if isinstance(v, list) else v.format(**f)

    # -- paragraphs
    def _bidi(self, p):
        if self.rtl:
            ppr = p._p.get_or_add_pPr()
            if ppr.find(qn("w:bidi")) is None:
                ppr.append(OxmlElement("w:bidi"))

    def _style_run(self, run, bold=False, italic=False, highlight=None, size=None):
        run.bold = bold or None
        run.italic = italic or None
        if size:
            run.font.size = Pt(size / 2)
        if highlight:
            run.font.highlight_color = WD_COLOR_INDEX.YELLOW
        if self.rtl:
            rpr = run._r.get_or_add_rPr()
            rpr.append(OxmlElement("w:rtl"))

    def add(self, kind, segments):
        """kind: title | head | body | b0 | b1 ; segments: list of (text, fmt)."""
        style = {"title": self.s_title, "head": self.s_head, "body": self.s_body,
                 "b0": self.s_b0, "b1": self.s_b1}[kind]
        p = self.doc.add_paragraph(style=style)
        if kind in ("b0", "b1") and style is None:  # template without list styles
            p.paragraph_format.left_indent = Twips(360 if kind == "b0" else 720)
            segments = [("• " if kind == "b0" else "– ", {})] + list(segments)
        if kind == "b1" and style == self.s_b0 and self.s_b0:
            p.paragraph_format.left_indent = Twips(720)
        for text, fmt in segments:
            if not text:
                continue
            for k, part in enumerate(text.split("\n")):
                r = p.add_run(part)
                self._style_run(r, **fmt)
                if k < len(text.split("\n")) - 1:
                    r.add_break()
        self._bidi(p)
        return p

    def tbd_seg(self, what):
        return (f"[{self.t('tbd')}: {what}]", {"highlight": "yellow"})

    def need(self, key):
        return {"tbd": self.t(key)}

    def item_segments(self, item, label=None):
        segs = []
        if label:
            segs.append((label + ": ", {"bold": True}))
        if item is None:
            return segs + [self.tbd_seg("?")]
        if isinstance(item, str):
            return segs + [(item, {})]
        if item.get("label"):
            segs.append((item["label"] + ": ", {"bold": True}))
        if item.get("text"):
            segs.append((item["text"], {}))
        if item.get("tbd"):
            if item.get("text"):
                segs.append((" ", {}))
            segs.append(self.tbd_seg(item["tbd"]))
        if item.get("status") == "planned":
            segs.append((f" ({self.t('planned')})", {"italic": True}))
        if not item.get("text") and not item.get("tbd"):
            segs.append(self.tbd_seg("?"))
        return segs

    def heading(self, key):
        p = self.add("head", [(self.t(key), {})])
        p.paragraph_format.keep_with_next = True

    def label_line(self, key):
        p = self.add("body", [(self.t(key), {"bold": True})])
        p.paragraph_format.keep_with_next = True

    def bullet(self, item, level=0, label=None, extra=None):
        segs = self.item_segments(item, label) + (extra or [])
        self.add("b0" if level == 0 else "b1", segs)
        if isinstance(item, dict):
            for s in item.get("sub", []) or []:
                self.bullet(s, level=1)

    def bullets(self, items, level=0, empty_key=None):
        if not items:
            if empty_key:
                self.bullet(self.need(empty_key), level)
            return
        for it in items:
            self.bullet(it, level)

    # -- tables
    def table(self, header, rows, widths):
        tot = sum(widths)
        widths = [int(w * self.text_width / tot) for w in widths]
        widths[-1] += self.text_width - sum(widths)
        tbl = OxmlElement("w:tbl")
        tp = OxmlElement("w:tblPr")
        tw = OxmlElement("w:tblW"); tw.set(qn("w:w"), str(sum(widths))); tw.set(qn("w:type"), "dxa"); tp.append(tw)
        if self.rtl:
            tp.append(OxmlElement("w:bidiVisual"))
        bd = OxmlElement("w:tblBorders")
        for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
            e = OxmlElement(f"w:{side}")
            e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "4"); e.set(qn("w:space"), "0"); e.set(qn("w:color"), "8A8A8A")
            bd.append(e)
        tp.append(bd)
        lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tp.append(lay)
        cm = OxmlElement("w:tblCellMar")
        for side, v in (("left", 80), ("right", 80)):
            e = OxmlElement(f"w:{side}"); e.set(qn("w:w"), str(v)); e.set(qn("w:type"), "dxa"); cm.append(e)
        tp.append(cm)
        tbl.append(tp)
        grid = OxmlElement("w:tblGrid")
        for w in widths:
            g = OxmlElement("w:gridCol"); g.set(qn("w:w"), str(w)); grid.append(g)
        tbl.append(grid)

        def run(text, bold=False, italic=False, highlight=None, size=18):
            r = OxmlElement("w:r"); rpr = OxmlElement("w:rPr")
            if bold:
                rpr.append(OxmlElement("w:b"))
            if italic:
                rpr.append(OxmlElement("w:i"))
            s = OxmlElement("w:sz"); s.set(qn("w:val"), str(size)); rpr.append(s)
            if highlight:
                h = OxmlElement("w:highlight"); h.set(qn("w:val"), highlight); rpr.append(h)
            if self.rtl:
                rpr.append(OxmlElement("w:rtl"))
            r.append(rpr)
            for k, part in enumerate(text.split("\n")):
                if k:
                    r.append(OxmlElement("w:br"))
                tt = OxmlElement("w:t"); tt.set(qn("xml:space"), "preserve"); tt.text = part; r.append(tt)
            return r

        def row(cells, is_header=False):
            tr = OxmlElement("w:tr")
            if is_header:
                trp = OxmlElement("w:trPr"); trp.append(OxmlElement("w:tblHeader")); tr.append(trp)
            for ci, cell in enumerate(cells):
                tc = OxmlElement("w:tc"); tcp = OxmlElement("w:tcPr")
                w = OxmlElement("w:tcW"); w.set(qn("w:w"), str(widths[ci])); w.set(qn("w:type"), "dxa"); tcp.append(w)
                if is_header:
                    sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), "E7ECEF")
                    tcp.append(sh)
                tc.append(tcp)
                p = OxmlElement("w:p"); ppr = OxmlElement("w:pPr")
                sp = OxmlElement("w:spacing"); sp.set(qn("w:before"), "20"); sp.set(qn("w:after"), "20"); ppr.append(sp)
                if self.rtl:
                    ppr.append(OxmlElement("w:bidi"))
                p.append(ppr)
                segs = cell if isinstance(cell, list) else [(str(cell) if cell is not None else "", {})]
                for text, fmt in segs:
                    f = dict(fmt)
                    if is_header:
                        f["bold"] = True
                    if "size" in f and f["size"] is None:
                        del f["size"]
                    if text:
                        p.append(run(text, **f))
                tc.append(p); tr.append(tc)
            tbl.append(tr)

        row(header, True)
        for r_ in rows:
            row(r_)
        self.body.insert(len(self.body) - 1, tbl)
        self.add("body", [])

    def cell(self, v):
        if v is None or v == "":
            return [("", {})]
        if isinstance(v, dict):
            segs = []
            if v.get("text"):
                segs.append((v["text"], {}))
            if v.get("status") == "planned":
                segs.append((f" ({self.t('planned')})", {"italic": True}))
            if v.get("tbd"):
                segs.append(((" " if segs else "") + f"[{self.t('tbd_short')}: {v['tbd']}]", {"highlight": "yellow"}))
            return segs or [(f"[{self.t('tbd_short')}]", {"highlight": "yellow"})]
        s = str(v)
        if s.strip().upper() in ("TBD", "?"):
            return [(f"[{self.t('tbd')}]", {"highlight": "yellow"})]
        return [(s, {})]


# ------------------------------------------------------------ validation ----
BANNED = re.compile(r"^\s*(understand|know|appreciate|be familiar|be aware|learn about)\b", re.I)


def validate(d, warn):
    top, sub = FW["top"], FW["sub"]
    if not FW["present"]:
        warn("No framework in the data (or --framework): competency and "
             f"{FW['top_plural']} sections are rendered as placeholders")
    elif not FW["has_top"] and d.get("epas"):
        warn(f"The framework has no {FW['top_plural']}, but the data lists some — NOT rendered")
    for e in d.get("epas", []):
        eid = str(e.get("epa"))
        if FW["has_top"] and eid not in EPAS:
            warn(f"Unknown {top} id: {eid}")
        for sid in e.get("sub_epas", []):
            sid = str(sid)
            if FW["has_top"] and sid not in SUB_EPAS:
                warn(f"Unknown {sub} '{sid}' ({top} {eid})")
            elif FW["has_top"] and SUB_PARENT.get(sid) != eid:
                warn(f"{sub} {sid} listed under {top} {eid}")
        if e.get("level") not in ("E", "P"):
            warn(f"{top} {eid}: level must be 'E' or 'P' — NOT rendered (exposure-only links belong in internal.exposure_only)")
        lv = e.get("supervision_level")
        if lv not in (None, "") and LEVELS and str(lv) not in LEVELS:
            warn(f"{top} {eid}: unknown {FW['level']} '{lv}'")
    for c in d.get("objectives", {}).get("competencies", []):
        if FW["has_comp"] and str(c.get("id")) not in COMPETENCIES:
            warn(f"Unknown {FW['comp'].lower()} id: {c.get('id')}")
    los = d.get("objectives", {}).get("learning_objectives", [])
    for o in los:
        if not isinstance(o, dict):
            continue
        for t in o.get("epas", []) or []:
            if FW["has_top"] and str(t) not in EPAS and str(t) not in SUB_EPAS:
                warn(f"Objective tag '{t}' is not a {top} or {sub} id in the framework")
        for c in o.get("competencies", []) or []:
            if FW["has_comp"] and str(c) not in COMPETENCIES:
                warn(f"Objective tag {FW['comp_short']}{c} is not a {FW['comp'].lower()} id in the framework")
    real = [o for o in los if isinstance(o, dict) and o.get("text") or isinstance(o, str)]
    if real and not (3 <= len(los) <= 5):
        warn(f"{len(los)} learning objectives (3-5 recommended)")
    lang = (d.get("meta", {}).get("language") or "en").lower()
    for o in los:
        txt = o if isinstance(o, str) else (o.get("text") or "")
        if lang.startswith("en") and BANNED.search(txt):
            warn(f"Objective starts with a non-observable verb: '{txt[:50]}...'")
    layout = d.get("layout", {})
    if lang and not lang.startswith("en") and not layout.get("labels"):
        warn(f"meta.language is '{lang}' but layout.labels is empty: headings and labels stay in English")
    for k in (layout.get("labels") or {}):
        if k not in T:
            warn(f"layout.labels: unknown key '{k}'")


# ------------------------------------------------------------------ build ----
def open_base(template):
    """The institution template (styles, page setup, headers/footers) with its body
    text removed, or a neutral default document."""
    doc = docx.Document(template) if template else docx.Document()
    body = doc.element.body
    for c in list(body):
        if c.tag != qn("w:sectPr"):
            body.remove(c)
    return doc


def text_width_of(doc):
    s = doc.sections[-1]
    return int((s.page_width - s.left_margin - s.right_margin) / 635)  # EMU -> twips


def build(d, template, letterhead, out):
    load_framework(d.get("framework"))
    layout = d.get("layout", {}) or {}
    doc = open_base(template)
    lh = read_letterhead(letterhead) if letterhead else None
    r = R(doc, lh["text_width"] if lh else text_width_of(doc), layout)
    validate(d, r.warnings.append)
    meta = d.get("meta", {})

    # title
    title = meta.get("course_title")
    ys = meta.get("year_semester")
    segs = [(title, {})] if title else [r.tbd_seg(r.t("need_title"))]
    segs += [(", " + ys, {})] if ys else [(", ", {}), r.tbd_seg(r.t("need_year"))]
    r.add("title", segs)

    def s_desc():
        r.heading("desc")
        r.add("body", r.item_segments(d.get("description") or r.need("need_desc")))

    def s_gen():
        r.heading("gen")
        g = d.get("general_info", {})
        for key, lab, need in (("credits", "credits", "need_credits"), ("meetings", "meetings", "need_meetings"),
                               ("director", "director", "need_director"), ("administrator", "admin", "need_admin")):
            if g.get(key) == "omit":
                continue
            r.bullet(g.get(key) or r.need(need), 0, label=r.t(lab))
        ins = g.get("instructors")
        if isinstance(ins, list) and ins:
            r.add("b0", [(r.t("instructors") + ":", {"bold": True})])
            for it in ins:
                r.bullet(it, 1)
        elif ins != "omit":
            r.bullet(ins if isinstance(ins, dict) else r.need("need_instructors"), 0, label=r.t("instructors"))
        if g.get("location") != "omit":
            r.bullet(g.get("location") or r.need("need_location"), 0, label=r.t("location"))

    def s_sched():
        r.heading("sched")
        s = d.get("schedule", {})
        r.label_line("activities")
        rows = s.get("rows", [])
        if rows:
            cols = ["date", "time", "location", "activity", "format", "epas"]
            heads = list(r.t("sched_cols"))
            widths = [1150, 950, 1250, 3510, 1300, 1200]
            if not FW["has_top"] or not any(row.get("epas") for row in rows):
                del cols[-1], heads[-1], widths[-1]
            if not any(row.get("location") for row in rows):
                i = cols.index("location")
                del cols[i], heads[i], widths[i]
            r.table(heads, [[r.cell(row.get(c)) for c in cols] for row in rows], widths)
        if s.get("rows_tbd") or not rows:
            r.add("body", [r.tbd_seg(s.get("rows_tbd") or r.t("need_sched"))])
        r.label_line("other")
        r.bullets(s.get("other", []), 0, "need_other")

    def s_mat():
        r.heading("mat")
        m = d.get("materials", {})
        for key, lab, need in (("reading", "reading", "need_reading"), ("methods", "methods", "need_methods"),
                               ("digital_tools", "tools", "need_tools")):
            r.label_line(lab)
            r.bullets(m.get(key, []), 0, need)
        if m.get("ai_policy"):
            r.label_line("ai_policy")
            r.bullet(m["ai_policy"], 0)

    def s_obj():
        r.heading("obj")
        o = d.get("objectives", {})
        r.label_line("lo")
        show_tags = o.get("show_tags", True)
        los = o.get("learning_objectives", [])
        if not los:
            r.bullet(r.need("need_lo"), 0)
        for lo in los:
            extra = []
            if show_tags and FW["present"] and isinstance(lo, dict):
                parts = []
                if lo.get("id"):
                    parts.append(str(lo["id"]))
                if lo.get("competencies") and FW["has_comp"]:
                    parts.append(", ".join(f"{FW['comp_short']}{c}" for c in lo["competencies"]))
                if lo.get("epas") and FW["has_top"]:
                    parts.append(f"{FW['top']} " + ", ".join(str(e) for e in lo["epas"]))
                if parts:
                    extra = [(" [" + " · ".join(parts) + "]", {"italic": True, "size": 18})]
            r.bullet(lo, 0, extra=extra)

        comps = o.get("competencies", [])
        if not FW["present"]:
            r.label_line("comp")
            r.bullet(r.need("need_framework"), 0)
        elif FW["has_comp"]:
            r.label_line("comp")
            if not comps:
                r.bullet(r.need("need_comp"), 0)
            for c in comps:
                segs = [(f"{c.get('id')}. {COMPETENCIES.get(str(c.get('id')), '?')}", {})]
                if c.get("elements"):
                    segs.append((" — " + c["elements"], {}))
                r.add("b0", segs)

        epas = sorted([e for e in d.get("epas", []) if e.get("level") in ("E", "P")],
                      key=lambda e: _sortkey(e.get("epa", "")))
        if not FW["has_top"]:
            return
        r.label_line("epa")
        if not epas:
            r.bullet(r.need("need_epa"), 0)
            return
        for e in epas:
            n = str(e.get("epa"))
            subs = ", ".join(str(x) for x in e.get("sub_epas", []))
            segs = [(f"{FW['top']} {n} — {EPAS.get(n, '?')}", {"bold": True})]
            if subs:
                segs.append((f" ({subs})", {}))
            if e.get("status") == "planned":
                segs.append((f" ({r.t('planned')})", {"italic": True}))
            segs.append((". ", {}))
            if e.get("milestone"):
                segs += [(f"{r.t('milestone')}: ", {"italic": True}), (e["milestone"], {})]
            elif e.get("milestone_tbd"):
                segs.append(r.tbd_seg(e["milestone_tbd"]))
            r.add("b0", segs)
        p = r.add("body", [(r.t("epa_table"), {"bold": True})])
        p.paragraph_format.keep_with_next = True
        trows = []
        for e in epas:
            n = str(e.get("epa"))
            subs = [str(x) for x in e.get("sub_epas", [])]
            subs_cell = [("\n".join(f"{sid} {SUB_EPAS.get(sid, '?')}" for sid in subs), {})] if subs else [("", {})]
            lvl = e.get("supervision_level")
            lvl = None if lvl in (None, "") else str(lvl)
            show = lvl is not None and (not LEVELS or lvl in LEVELS)
            kind = r.t("evidence") if e.get("level") == "E" else r.t("practice")
            lvl_cell = ([(f"{FW['level']} {lvl}", {})] if show else []) + [(("\n" if show else "") + kind, {"italic": True})]
            trows.append([
                [(f"{FW['top']} {n}", {"bold": True}), (" " + EPAS.get(n, "?"), {})],
                subs_cell,
                r.cell(e.get("activities") or r.need("need_activities")),
                r.cell(e.get("evidence") or (r.need("need_evidence") if e.get("level") == "E" else "")),
                lvl_cell,
            ])
        r.table(r.t("epa_cols"), trows, [1900, 2500, 1950, 2060, 950])
        legend = r.t("legend")
        if LEVELS and any(e.get("supervision_level") not in (None, "") for e in epas):
            levels = ", ".join(f"{k} = {v}" for k, v in sorted(LEVELS.items(), key=lambda kv: _sortkey(kv[0])))
            legend = r.labels["legend_levels"].format(level=FW["level"], levels=levels) + legend
        r.add("body", [(legend, {"italic": True, "size": 16})])

    def s_grade():
        r.heading("grade")
        a = d.get("assessment", {})
        r.bullet(a.get("grading_type") or r.need("need_gtype"), 0, label=r.t("gtype"))
        for key, lab, need in (("forms", "forms", "need_forms"), ("feedback", "feedback", "need_feedback"),
                               ("criteria", "criteria", "need_criteria")):
            r.label_line(lab)
            r.bullets(a.get(key, []), 0, need)

    fns = {"desc": s_desc, "gen": s_gen, "sched": s_sched, "mat": s_mat, "obj": s_obj, "grade": s_grade}
    extras = {}
    for x in layout.get("extra_sections", []) or []:
        extras.setdefault(x.get("after", "grade"), []).append(x)
    order = layout.get("order") or SECTIONS
    for k in order:
        if k not in fns:
            r.warnings.append(f"layout.order: unknown section '{k}'")
            continue
        fns[k]()
        for x in extras.get(k, []):
            p = r.add("head", [(x.get("heading", "?"), {})])
            p.paragraph_format.keep_with_next = True
            r.bullets(x.get("items", []), 0)
    for k in SECTIONS:
        if k not in order and k not in (layout.get("omit") or []):
            r.warnings.append(f"Section '{k}' is not in layout.order (add it to layout.omit if that is intended)")
    if d.get("ai_statement"):
        r.heading("ai")
        r.add("body", r.item_segments(d["ai_statement"]))

    doc.core_properties.title = meta.get("course_title") or "Syllabus"
    doc.core_properties.subject = "Syllabus"
    if meta.get("language"):
        doc.core_properties.language = meta["language"]
    doc.save(out)
    if lh:
        apply_letterhead(out, lh)
    embed(out, d)
    return r.warnings


# ------------------------------------------------------------ letterhead ----
REL_HEADER = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/header"
REL_FOOTER = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer"
CT_HEADER = "application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"
CT_FOOTER = "application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"
MEDIA_CT = {"jpg": "image/jpeg", "jpeg": "image/jpeg", "png": "image/png", "gif": "image/gif", "emf": "image/x-emf", "wmf": "image/x-wmf"}


def _rels(xml):
    return {m.group(1): (m.group(2), m.group(3)) for m in re.finditer(
        r'<Relationship [^>]*?Id="([^"]+)"[^>]*?Type="([^"]+)"[^>]*?Target="([^"]+)"', xml)}


def read_letterhead(path):
    """Collect page setup and the header/footer parts (with their media) actually used by the letterhead."""
    with zipfile.ZipFile(path) as z:
        doc = z.read("word/document.xml").decode("utf-8")
        rels = _rels(z.read("word/_rels/document.xml.rels").decode("utf-8"))
        sect = re.findall(r"<w:sectPr\b.*?</w:sectPr>", doc, re.S)[-1]
        pgsz = re.search(r"<w:pgSz\b[^>]*/>", sect).group(0)
        pgmar = re.search(r"<w:pgMar\b[^>]*/>", sect).group(0)
        W = int(re.search(r'w:w="(\d+)"', pgsz).group(1))
        L = int(re.search(r'w:left="(\d+)"', pgmar).group(1))
        Rm = int(re.search(r'w:right="(\d+)"', pgmar).group(1))
        title_pg = "<w:titlePg" in sect
        parts = []  # (kind, type, xml, rels_xml, media{name:bytes})
        for m in re.finditer(r'<w:(header|footer)Reference w:type="(\w+)" r:id="([^"]+)"/>', sect):
            kind, typ, rid = m.groups()
            if typ == "even" or (typ == "first" and not title_pg):
                continue  # not displayed by the letterhead itself
            target = rels[rid][1]
            xml = z.read("word/" + target).decode("utf-8")
            rpath = f"word/_rels/{os.path.basename(target)}.rels"
            rxml, media = None, {}
            if rpath in z.namelist():
                rxml = z.read(rpath).decode("utf-8")
                for _id, (_t, tgt) in _rels(rxml).items():
                    if tgt.startswith("media/"):
                        media[tgt] = z.read("word/" + tgt)
            parts.append((kind, typ, xml, rxml, media))
    return {"pgsz": pgsz, "pgmar": pgmar, "text_width": W - L - Rm, "title_pg": title_pg, "parts": parts}


def apply_letterhead(path, lh):
    tmp = path + ".lh"
    with zipfile.ZipFile(path) as zin:
        names = zin.namelist()
        files = {n: zin.read(n) for n in names}
    refs, ct_add, rel_add = [], [], []
    for i, (kind, typ, xml, rxml, media) in enumerate(lh["parts"], 1):
        name = f"{kind}_letterhead{i}.xml"
        if rxml:
            for old in media:
                new = f"media/letterhead{i}_{os.path.basename(old)}"
                files["word/" + new] = media[old]
                rxml = rxml.replace(f'Target="{old}"', f'Target="{new}"')
                ext = old.rsplit(".", 1)[-1].lower()
                ct_add.append(f'<Default Extension="{ext}" ContentType="{MEDIA_CT.get(ext, "application/octet-stream")}"/>')
            files[f"word/_rels/{name}.rels"] = rxml.encode("utf-8")
        files["word/" + name] = xml.encode("utf-8")
        rid = f"rIdLetterhead{i}"
        rel_add.append(f'<Relationship Id="{rid}" Type="{REL_HEADER if kind == "header" else REL_FOOTER}" Target="{name}"/>')
        ct_add.append(f'<Override PartName="/word/{name}" ContentType="{CT_HEADER if kind == "header" else CT_FOOTER}"/>')
        refs.append(f'<w:{kind}Reference w:type="{typ}" r:id="{rid}"/>')

    ct = files["[Content_Types].xml"].decode("utf-8")
    for c in ct_add:
        m = re.match(r'<Default Extension="(\w+)"', c)
        if m and f'Extension="{m.group(1)}"' in ct:
            continue
        if c not in ct:
            ct = ct.replace("</Types>", c + "</Types>")
    files["[Content_Types].xml"] = ct.encode("utf-8")
    rels = files["word/_rels/document.xml.rels"].decode("utf-8")
    files["word/_rels/document.xml.rels"] = rels.replace("</Relationships>", "".join(rel_add) + "</Relationships>").encode("utf-8")

    doc = files["word/document.xml"].decode("utf-8")
    sect = re.findall(r"<w:sectPr\b.*?</w:sectPr>", doc, re.S)[-1]
    new = re.sub(r"<w:(header|footer)Reference\b[^>]*/>", "", sect)
    new = re.sub(r"<w:pgSz\b[^>]*/>", lh["pgsz"], new)
    new = re.sub(r"<w:pgMar\b[^>]*/>", lh["pgmar"], new)
    new = re.sub(r"(<w:sectPr\b[^>]*>)", r"\1" + "".join(refs), new, count=1)
    if lh["title_pg"] and "<w:titlePg" not in new:
        new = new.replace("</w:sectPr>", "<w:titlePg/></w:sectPr>")
    doc = doc.replace(sect, new)
    if 'xmlns:r="' not in doc[:3000]:
        sys.exit("document.xml lacks the r: namespace")
    files["word/document.xml"] = doc.encode("utf-8")

    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for n, data in files.items():
            zout.writestr(n, data)
    os.replace(tmp, path)


# --------------------------------------------------------------- embed ------
def embed(path, d):
    payload = base64.b64encode(json.dumps(d, ensure_ascii=False, indent=1).encode("utf-8")).decode("ascii")
    item = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
            f'<syllabusBuilderData xmlns="{NS_DATA}" encoding="base64-json">{payload}</syllabusBuilderData>')
    props = ('<?xml version="1.0" encoding="UTF-8" standalone="no"?>\n'
             '<ds:datastoreItem ds:itemID="{7B2E4C1A-9D3F-4E8B-A6C2-5F1D0E9B8A77}" '
             'xmlns:ds="http://schemas.openxmlformats.org/officeDocument/2006/customXml">'
             f'<ds:schemaRefs><ds:schemaRef ds:uri="{NS_DATA}"/></ds:schemaRefs></ds:datastoreItem>')
    item_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
                 '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                 '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/customXmlProps" '
                 'Target="itemProps_sb.xml"/></Relationships>')
    tmp = path + ".tmp"
    with zipfile.ZipFile(path) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        names = zin.namelist()
        for n in names:
            if n.startswith("customXml/") and "_sb" in n:
                continue  # replace previous embed
            data = zin.read(n)
            if n == "[Content_Types].xml":
                s = data.decode("utf-8")
                if "itemProps_sb.xml" not in s:
                    s = s.replace("</Types>",
                                  '<Override PartName="/customXml/itemProps_sb.xml" '
                                  'ContentType="application/vnd.openxmlformats-officedocument.customXmlProperties+xml"/></Types>')
                if 'Extension="xml"' not in s:
                    s = s.replace("</Types>", '<Default Extension="xml" ContentType="application/xml"/></Types>')
                data = s.encode("utf-8")
            if n == "word/_rels/document.xml.rels":
                s = data.decode("utf-8")
                if "customXml/item_sb.xml" not in s:
                    s = s.replace("</Relationships>",
                                  '<Relationship Id="rIdSyllabusData" '
                                  'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/customXml" '
                                  'Target="../customXml/item_sb.xml"/></Relationships>')
                data = s.encode("utf-8")
            zout.writestr(n, data)
        zout.writestr("customXml/item_sb.xml", item)
        zout.writestr("customXml/itemProps_sb.xml", props)
        zout.writestr("customXml/_rels/item_sb.xml.rels", item_rels)
    os.replace(tmp, path)


# -------------------------------------------------------------- report ------
def report(d):
    load_framework(d.get("framework"))
    meta, it = d.get("meta", {}), d.get("internal", {})
    L = [f"# Course-leader report — {meta.get('course_title', '?')}",
         f"Framework: {(d.get('framework') or {}).get('name', 'none supplied')}",
         f"Version {meta.get('version', 1)} · {meta.get('last_updated', date.today().isoformat())} · stage: {meta.get('program_stage', '?')}"]
    if it.get("section_status"):
        L += ["", "## Section status", "| Section | Status |", "|---|---|"]
        L += [f"| {k} | {v} |" for k, v in it["section_status"].items()]
    if it.get("links"):
        L += ["", f"## {FW['top']} links (evidence E / practice P)",
              f"| {FW['sub'] if SUB_EPAS else FW['top']} | E/P | Activity | Source | Evidence artifact |", "|---|---|---|---|---|"]
        for l in it["links"]:
            item = l.get("sub_epa") or l.get("item") or l.get("epa")
            L.append(f"| {item} | {l.get('level')}{' (planned)' if l.get('status') == 'planned' else ''} | {l.get('activity', '')} | {l.get('source', '')} | {l.get('artifact', '')} |")
    for key, title in (("exposure_only", f"Exposure only (taught about, not performed — not {FW['top']} evidence)"),
                       ("cheap_upgrades", "Cheap upgrades (practice → evidence with a small addition)"),
                       ("gaps", "Missing information"),
                       ("open_questions", "Open questions for the course leader"),
                       ("framework_issues", "Framework inconsistencies affecting this course"),
                       ("material_issues", "Inconsistencies and problems found in the course material"),
                       ("handoffs", "Suggested next steps with other skills")):
        if it.get(key):
            L += ["", f"## {title}"] + [f"- {x}" if isinstance(x, str) else f"- {json.dumps(x, ensure_ascii=False)}" for x in it[key]]
    mc = it.get("matrix_check")
    if mc:
        L += ["", f"## Program matrix check (column: {meta.get('matrix_column', '?')})"]
        for k, lab in (("expected_found", "Expected and found"), ("expected_missing", "Expected, not found"),
                       ("unexpected_found", "Found, not in matrix")):
            L.append(f"- **{lab}:** {', '.join(str(x) for x in mc.get(k, [])) or '—'}")
    if it.get("changelog"):
        L += ["", "## Change log"] + [f"- v{c.get('version')} ({c.get('date')}): {c.get('changes')}" for c in it["changelog"]]
    L += ["", "_This syllabus and its competency map were drafted with AI assistance and need the course leader's approval._"]
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("data"); ap.add_argument("out")
    ap.add_argument("--framework", help="framework JSON (references/framework-schema.md); stored into the data")
    ap.add_argument("--template", help="the institution's syllabus template (.docx); stored path is not kept")
    ap.add_argument("--letterhead", help="a .docx whose page setup and header/footer go on every page")
    ap.add_argument("--report")
    a = ap.parse_args()
    with open(a.data, encoding="utf-8") as f:
        d = json.load(f)
    if a.framework:
        with open(a.framework, encoding="utf-8") as f:
            d["framework"] = json.load(f)
        with open(a.data, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
    warns = build(d, a.template, a.letterhead, a.out)
    if a.report:
        with open(a.report, "w", encoding="utf-8") as f:
            f.write(report(d))
    for w in warns:
        print("WARNING:", w)
    print(f"Built {a.out}" + (f" and {a.report}" if a.report else ""))


if __name__ == "__main__":
    main()
