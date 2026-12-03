"""
Usage reports as they appear on the website.

Each recorded report is kept in community/reports/<issue>.yaml, so the skill page can show it in full
and readers never have to leave the platform. The GitHub issue stays the source record.

Written by tools/usage_report.py when a report is recorded; removed by tools/withdraw_report.py when it
is withdrawn. A person's name and role are kept only when they ticked "Credit me by name".
"""
import html
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "community" / "reports"

# Form question (prefix) -> stored key, in the order they are shown.
FIELDS = [
    ("AI tool", "tool"),
    ("Plan or version", "plan"),
    ("Skill version", "skill_version"),
    ("How did you use it", "use"),
    ("Task", "task"),
    ("Outcome", "outcome"),
    ("Roughly how long", "time"),
    ("What worked", "worked"),
    ("What didn't work", "didnt"),
    ("What you changed", "changed"),
    ("Would you use it again", "again"),
]
LABELS = {"use": "How it was used", "task": "Task", "outcome": "Outcome", "time": "Time to a usable result",
          "worked": "What worked", "didnt": "What didn't work", "changed": "What they changed",
          "again": "Would use it again", "text": "Report"}
SHOWN = ["use", "task", "outcome", "time", "worked", "didnt", "changed", "again", "text"]


def from_form(get, issue, date, skill, institution):
    """The publishable part of a usage report form (get(prefix) returns an answer)."""
    r = {"issue": int(issue), "date": str(date), "skill": skill, "institution": institution}
    for prefix, key in FIELDS:
        v = (get(prefix) or "").strip()
        if v:
            r[key] = v[:2000]
    if "[x]" in (get("Credit") or "").lower():
        for prefix, key in (("Your name", "person"), ("Your role", "role")):
            v = (get(prefix) or "").strip()
            if v:
                r[key] = v[:150]
    return r


def path(issue):
    return DIR / f"{int(issue)}.yaml"


def save(r):
    DIR.mkdir(parents=True, exist_ok=True)
    path(r["issue"]).write_text(yaml.safe_dump(r, sort_keys=False, allow_unicode=True, width=1000), encoding="utf-8")


def remove(issue):
    p = path(issue)
    if p.exists():
        p.unlink()


def load_all():
    if not DIR.exists():
        return []
    out = []
    for p in sorted(DIR.glob("*.yaml")):
        r = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        if r.get("issue") and r.get("skill"):
            out.append(r)
    return out


def issues():
    return {r["issue"]: r for r in load_all()}


def for_skill(skill):
    return sorted((r for r in load_all() if r["skill"] == skill), key=lambda r: (str(r["date"]), r["issue"]), reverse=True)


def validate(skill_names, institutions):
    errors = []
    for r in load_all():
        tag = f"[reports] {r.get('issue')}.yaml"
        if r["skill"] not in skill_names:
            errors.append(f"{tag}: unknown skill '{r['skill']}'")
        if r.get("institution") not in institutions:
            errors.append(f"{tag}: unknown institution '{r.get('institution')}'")
    return errors


def _para(text):
    """Plain text with light markdown (bold, line breaks) made safe for the page."""
    import re
    t = html.escape(str(text))
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    paras = [p.strip() for p in t.split("\n\n") if p.strip()]
    return "".join(f"<p>{p.replace(chr(10), '<br>')}</p>" for p in paras)


def html_block(skill, insts, repo):
    rs = for_skill(skill)
    if not rs:
        return ('<p class="empty-variants">No usage reports yet. '
                f'<a href="../share.html?skill={html.escape(skill)}#report">Be the first to send one</a>.</p>')
    out = []
    for r in rs:
        i = insts.get(r["institution"], {})
        who = ", ".join(x for x in (r.get("person"), r.get("role")) if x)
        head = " · ".join(x for x in (
            f"{who}, {i.get('name', r['institution'])}" if who else i.get("name", r["institution"]),
            r.get("tool", "") + (f" ({r['plan']})" if r.get("plan") else ""),
        ) if x)
        try:
            import datetime
            d = datetime.date.fromisoformat(str(r["date"])).strftime("%d %b %Y")
        except ValueError:
            d = str(r["date"])
        rows = "".join(f"<dt>{LABELS[k]}</dt><dd>{_para(r[k])}</dd>" for k in SHOWN if r.get(k))
        src = f"https://github.com/{repo}/issues/{r['issue']}"
        out.append(f'<article class="report" id="report-{r["issue"]}"><h3>{html.escape(head)}</h3>'
                   f'<p class="r-meta"><time datetime="{html.escape(str(r["date"]))}">{d}</time>'
                   f'{" · skill version " + html.escape(r["skill_version"]) if r.get("skill_version") else ""}'
                   f' · <a href="{src}">Report #{r["issue"]}</a></p><dl>{rows}</dl></article>')
    return "".join(out)
