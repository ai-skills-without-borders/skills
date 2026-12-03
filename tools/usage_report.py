"""
Record a usage report: update the skill's card and the community record.

    python tools/usage_report.py BODY_FILE --issue N --author LOGIN --date YYYY-MM-DD [--skill NAME]

From the report it sets:
  used_at      the reporting institution, if it may be listed
  tested_in    the tool used, as "works", when the output was used
  maturity     at the institution that wrote it: -> Tested at origin (any use);
               at another institution: -> Tried elsewhere (preparing teaching or a trial),
                                       -> Used elsewhere (real teaching with learners; the top level).
               The output must have been used, as-is or after edits; a report saying it was not used
               never moves the level, and a level never moves down. Reviewed is never set automatically.
               Reviewed is never set automatically.
  evidence     one more sentence, linking the report
  last_tested  the month of the report
  reports      the full report, kept in community/reports/<issue>.yaml for the skill page
and adds a usage-report contribution. Prints a short summary for the issue comment as its last lines.
Exits with status 2 when it can't tell the skill or the institution, so a person can help.
"""
import argparse
import json
import re
import sys
from pathlib import Path

import yaml

import issue_to_skill as its
import issue_triage
import forms
import community
import reports

ROOT = Path(__file__).resolve().parent.parent
LADDER = ["draft", "tested-at-origin", "tried-elsewhere", "reviewed", "used-elsewhere"]
TOOL_KEYS = {"claude": "claude", "chatgpt": "chatgpt", "gemini": "gemini", "copilot": "copilot"}


def load_record():
    p = ROOT / "community" / "contributors.yaml"
    rec = yaml.safe_load(p.read_text(encoding="utf-8"))
    insts = rec.get("institutions") or {}
    if isinstance(insts, dict):  # the record keys institutions by id
        rec["institutions"] = [dict(v, id=k) for k, v in insts.items()]
    return p, rec


def find_institution(rec, name, author):
    """A listed institution only (no adding): the named one, else the author's earlier one."""
    insts = {i["id"]: i for i in rec.get("institutions") or []}
    iid = community.match_institution(insts, name)
    if iid:
        return iid
    # No usable answer: the institution of the author's earlier contributions (GitHub submissions only).
    for c in reversed(rec.get("contributions") or [] if author else []):
        if str(c.get("github", "")).lower() == author.lower():
            return c["institution"]
    return ""


def origin_id(rec, card):
    o = (card.get("origin_institution") or "").lower()
    for i in rec.get("institutions") or []:
        if i["name"].lower() == o or i["name"].lower() in o or o in i["name"].lower():
            return i["id"]
    return ""


LOG = ROOT / "community" / "report-log.yaml"


def log_change(issue, what):
    """What each automatic report changed, so a maintainer can withdraw it with one label."""
    log = yaml.safe_load(LOG.read_text(encoding="utf-8")) if LOG.exists() else None
    log = log or {}
    log[int(issue)] = {k: v for k, v in what.items() if v}
    LOG.write_text("# What each automatic usage report changed; read by tools/withdraw_report.py.\n"
                   + yaml.safe_dump(log, sort_keys=True, allow_unicode=True, width=1000), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("body")
    ap.add_argument("--issue", required=True)
    ap.add_argument("--author", required=True)
    ap.add_argument("--date", required=True)
    ap.add_argument("--skill", default="")
    a = ap.parse_args()
    body = Path(a.body).read_text(encoding="utf-8")
    f = its.parse_form(body)
    get = lambda p: its.field(f, p)

    skill = a.skill or issue_triage.find_skill(get("Skill") or body)
    if not skill:
        print("Could not tell which skill this report is about.", file=sys.stderr)
        sys.exit(2)
    rec_path, rec = load_record()
    inst = find_institution(rec, get("Institution"), a.author)
    new_inst = False
    if not inst:
        # A new institution joins the community map automatically, placed at its country's centre.
        inst, new_inst = community.find_or_add_institution(get("Institution"), get("Country"))
        if not inst:
            print("Could not recognise the country, so the institution couldn't be placed on the map.", file=sys.stderr)
            sys.exit(2)
        rec_path, rec = load_record()
    inst_name = next(i["name"] for i in rec["institutions"] if i["id"] == inst)

    card_path = ROOT / "skills" / skill / "card.yaml"
    text = card_path.read_text(encoding="utf-8")
    header = "".join(l for l in text.splitlines(True) if l.startswith("#"))
    card = yaml.safe_load(text)
    changes = []

    form = bool(get("How did you use it"))
    if not form:
        # A report in free text can't say for sure whether this skill's output was used in teaching,
        # so nothing is changed; the contributor is asked to send it through the form.
        print("needs-form", file=sys.stderr)
        sys.exit(3)
    # The form's context answer is shown in the evidence line. Any context moves the level up, as long as
    # the form says the skill's output was used (as-is or after edits).
    context = get("How did you use it").lower()
    real = "real teaching" in context
    prep = "preparing" in context
    outcome = get("Outcome").lower()
    used = bool(outcome) and "not used" not in outcome
    as_is = "as-is" in outcome or "as is" in outcome
    listing = form and "[x]" in get("Listing").lower()
    tool_answer = get("AI tool").lower()
    tool = next((v for k, v in TOOL_KEYS.items() if k in tool_answer), "")

    if listing and inst not in (card.get("used_at") or []):
        card["used_at"] = (card.get("used_at") or []) + [inst]
        changes.append(f"added {inst_name} to the institutions using it")
    tool_shown = next((t for t in forms.TOOLS if t.lower() == get("AI tool").strip().lower()), "")
    if tool and used and (card.get("tested_in") or {}).get(tool) != "works":
        card.setdefault("tested_in", {})[tool] = "works"
        changes.append(f"marked it as working in {tool}")
    level = card.get("maturity", "draft")
    if used:
        target = ("tested-at-origin" if inst == origin_id(rec, card)
                  else "used-elsewhere" if real else "tried-elsewhere")
        if LADDER.index(target) > LADDER.index(level):
            card["maturity"] = target
            changes.append(f"moved it from {level} to {target}")
    tool_shown = next((t for t in forms.TOOLS if t.lower() == get("AI tool").strip().lower()), "")  # only known answers reach the page
    how = "in real teaching" if real else "while preparing teaching" if prep else "in a trial"
    sentence = (f"{'Used' if used else 'Tried'} {how}{', output used as-is,' if as_is else '' if used else ', output not used,'} at {inst_name}"
                f"{f' with {tool_shown}' if tool_shown and not tool_shown.lower().startswith('another') else ''}"
                f", as reported in issue #{a.issue}.")
    ev = (card.get("evidence") or "").strip()
    if f"#{a.issue}" not in ev:
        card["evidence"] = (ev + " " + sentence).strip()
        changes.append("added the report to the evidence line")
    last_before = card.get("last_tested")
    card["last_tested"] = a.date[:7]

    card_path.write_text(header + yaml.safe_dump(card, sort_keys=False, allow_unicode=True, width=1000), encoding="utf-8")
    log_change(a.issue, {"skill": skill, "institution": inst, "added_institution": inst if new_inst else None,
                         "added_used_at": inst if any("institutions using it" in c for c in changes) else None,
                         "tested_in": tool if any("working in" in c for c in changes) else None,
                         "maturity_from": level if card.get("maturity") != level else None,
                         "last_tested_from": "never" if not last_before else (str(last_before) if str(last_before) != a.date[:7] else None),
                         "sentence": sentence if any("evidence" in c for c in changes) else None})

    # The full report, shown on the skill page (name and role only with consent).
    if not reports.path(a.issue).exists():
        reports.save(reports.from_form(get, a.issue, a.date, skill, inst))
        changes.append("added the full report to the skill page")

    link = f"https://github.com/ai-skills-without-borders/skills/issues/{a.issue}"
    if not any(c.get("link") == link for c in rec.get("contributions") or []):
        name = get("Your name")
        lines = [f"  - date: {a.date}", "    type: usage-report", f"    institution: {inst}", f"    skill: {skill}"]
        if name and "[x]" in get("Credit").lower():
            lines.append(f"    person: {json.dumps(name, ensure_ascii=False)}")
        lines += ([f"    github: {a.author}"] if a.author else []) + [f"    link: {link}"]
        with rec_path.open("a", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
        changes.append("recorded the report on the community page")

    print(skill)
    print("; ".join(changes) if changes else "nothing new to record")


if __name__ == "__main__":
    main()
