#!/usr/bin/env python3
"""
Validate the skills library and build its downloads and catalog site.

Usage:
    python tools/build.py --check     # validate only; exit 1 on errors
    python tools/build.py             # validate, then build dist/ and docs/

Builds:
    dist/zips/<skill>.zip       skill folder at the top of the ZIP, for upload to Claude and ChatGPT
    dist/zips/<skill>-gemini-copilot.zip   SKILL.md at the top of the ZIP, for Gemini and Microsoft 365 Copilot
    dist/paste/<skill>.md       single-file paste-in version for GPTs, Gems, Projects
    dist/catalog.json           machine-readable catalog of all skill cards
    docs/                       the multi-page website (see tools/website.py)
    README.md                   the skills table between the CATALOG markers

Requires PyYAML and Markdown.
"""
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import community  # noqa: E402
import principles  # noqa: E402
import reports  # noqa: E402
import workshops  # noqa: E402
import install  # noqa: E402
import forms  # noqa: E402
import website  # noqa: E402  (tools/website.py)

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
VARIANTS = ROOT / "variants"
DIST = ROOT / "dist"
DOCS = ROOT / "docs"

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MATURITY = ["draft", "tested-at-origin", "tried-elsewhere", "reviewed", "used-elsewhere"]
TOOL_STATES = {"untested", "works", "works-with-limits", "broken"}
CARD_REQUIRED = ["name", "title", "version", "summary", "tasks", "users", "audience", "inputs", "outputs",
                 "runs_code", "maturity", "tested_in", "maintainers", "license"]
# Product-specific tokens that make a skill non-portable
FORBIDDEN = [r"ask_user_input_v\d", r"present_files", r"/mnt/user-data", r"/mnt/skills", r"\bAskUserQuestion\b"]
PASTE_INSTRUCTION_LIMIT = 8000  # custom GPT instructions are limited in length
SKIP_IN_ZIP = {"__pycache__", ".DS_Store"}


def read_frontmatter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        return None, text
    return yaml.safe_load(m.group(1)) or {}, m.group(2)


def skill_dirs():
    shared = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    variants = sorted(p for inst in VARIANTS.iterdir() if inst.is_dir() for p in inst.iterdir() if p.is_dir()) \
        if VARIANTS.exists() else []
    return [(d, False) for d in shared] + [(d, True) for d in variants]


def validate():
    errors, warnings, skills = [], [], []
    shared_names = {p.name for p in SKILLS.iterdir() if p.is_dir()}
    for d, is_variant in skill_dirs():
        tag = f"[{'variant ' if is_variant else ''}{d.name}]"
        skill_md = d / "SKILL.md"
        if not skill_md.exists():
            errors.append(f"{tag} missing SKILL.md"); continue
        fm, body = read_frontmatter(skill_md)
        if fm is None:
            errors.append(f"{tag} SKILL.md has no YAML frontmatter"); continue
        name, desc = fm.get("name"), fm.get("description", "")
        if name != d.name:
            errors.append(f"{tag} frontmatter name '{name}' must equal folder name")
        if not name or not NAME_RE.match(str(name)) or len(str(name)) > 64:
            errors.append(f"{tag} name must be lowercase-with-hyphens, max 64 chars")
        if not desc:
            errors.append(f"{tag} description is missing")
        elif len(desc) > 1024:
            errors.append(f"{tag} description is {len(desc)} chars (max 1024)")
        lines = body.count("\n")
        if lines > 500:
            warnings.append(f"{tag} SKILL.md body is {lines} lines; consider moving detail to references/")

        # referenced files must exist
        all_text = "\n".join(p.read_text(encoding="utf-8", errors="ignore")
                             for p in d.rglob("*.md"))
        for ref in sorted(set(re.findall(r"`((?:references|profiles|scripts)/[\w./-]+\.(?:md|py))`", body))):
            if not (d / ref).exists():
                errors.append(f"{tag} SKILL.md references missing file {ref}")
        for pat in FORBIDDEN:
            if re.search(pat, all_text):
                errors.append(f"{tag} contains product-specific token /{pat}/ — make it tool-agnostic")

        # card
        card_path = d / "card.yaml"
        if not card_path.exists():
            errors.append(f"{tag} missing card.yaml"); continue
        card = yaml.safe_load(card_path.read_text(encoding="utf-8")) or {}
        for k in CARD_REQUIRED:
            if k not in card:
                errors.append(f"{tag} card.yaml missing '{k}'")
        users = card.get("users") or []
        if not users or not set(users) <= {"educators", "learners", "program-staff"}:
            errors.append(f"{tag} card.yaml users must list one or more of: educators, learners, program-staff")
        if card.get("name") != d.name:
            errors.append(f"{tag} card.yaml name must equal folder name")
        if card.get("maturity") not in MATURITY:
            errors.append(f"{tag} card.yaml maturity must be one of {MATURITY}")
        for tool, state in (card.get("tested_in") or {}).items():
            if state not in TOOL_STATES:
                errors.append(f"{tag} tested_in.{tool} must be one of {sorted(TOOL_STATES)}")
        has_scripts = (d / "scripts").exists() and any((d / "scripts").glob("*.py"))
        if has_scripts != bool(card.get("runs_code")):
            errors.append(f"{tag} card.yaml runs_code={card.get('runs_code')} but scripts/ {'exists' if has_scripts else 'is empty'}")
        if card.get("maturity") in ("tried-elsewhere", "reviewed", "used-elsewhere") and not (card.get("used_at") or reports.for_skill(card["name"])):
            errors.append(f"{tag} maturity '{card['maturity']}' needs evidence: used_at or a usage report")
        if card.get("maturity") != "draft" and not card.get("evidence"):
            errors.append(f"{tag} maturity '{card['maturity']}' needs an evidence line: where it was used and how it was tested")
        if any(v in ("works", "works-with-limits", "broken") for v in (card.get("tested_in") or {}).values()) and not card.get("evidence"):
            warnings.append(f"{tag} tested_in has results but no evidence line saying who tested it and when")
        if card.get("maturity") == "reviewed" and not card.get("reviewers"):
            errors.append(f"{tag} maturity 'reviewed' needs reviewers")
        if len(body) > PASTE_INSTRUCTION_LIMIT:
            warnings.append(f"{tag} instructions are {len(body)} chars; paste-in GPT users must upload them as a file")

        if is_variant:
            parent = card.get("variant_of")
            if parent not in shared_names:
                errors.append(f"{tag} card.yaml variant_of '{parent}' is not a shared skill")
            if d.name in shared_names:
                errors.append(f"{tag} a variant needs its own name, e.g. {d.name}-{d.parent.name}")
            for k in ("institution", "changes"):
                if not card.get(k):
                    errors.append(f"{tag} card.yaml missing '{k}' (required for variants)")
        card["description"] = desc
        card["_dir"] = d
        card["_variant"] = is_variant
        skills.append(card)
    return skills, errors, warnings


def build_zip(card):
    """Two ZIPs, because the tools disagree on the layout:
    <skill>.zip has the skill folder at the top (Claude needs this);
    <skill>-gemini-copilot.zip has SKILL.md at the top (Gemini and Microsoft 365 Copilot need this)."""
    d = card["_dir"]
    files = [p for p in sorted(d.rglob("*")) if p.is_file() and not (set(p.parts) & SKIP_IN_ZIP)]
    outs = []
    for out, top in ((DIST / "zips" / f"{d.name}.zip", Path(d.name)), (DIST / "zips" / f"{d.name}-gemini-copilot.zip", Path())):
        with zipfile.ZipFile(out, "w", zipfile.ZIP_STORED) as z:
            for p in files:
                # Fixed timestamps and no compression: the same skill gives identical bytes on every machine.
                info = zipfile.ZipInfo(str(top / p.relative_to(d)), date_time=(2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_STORED
                z.writestr(info, p.read_bytes())
        outs.append(out)
    return outs[0]


def build_paste(card, cfg):
    d = card["_dir"]
    _, body = read_frontmatter(d / "SKILL.md")
    parts = [
        f"# {card['title']} — paste-in version",
        "",
        f"From the {cfg['library_name']} library, v{card['version']} ({card['license']}). "
        f"Source: https://github.com/{cfg['repo']}/tree/main/{d.relative_to(ROOT).as_posix()}",
        "",
        "How to use: paste the **Instructions** section into the instructions of a custom GPT, Gem or Project "
        "(or at the start of a chat). Add the **Reference files** as knowledge files, or paste them too if there is room. "
        "Where the instructions mention a file such as `references/x.md`, it is included below under that name.",
    ]
    if card.get("runs_code"):
        parts.append("\nThis skill has optional scripts that a paste-in version can't run. Do the same checks by reading.")
    parts += ["", "---", "", "## Instructions", "", f"Use this when: {card['description']}", "", body.strip(), ""]
    refs = [p for p in sorted(d.rglob("*.md")) if p.name != "SKILL.md" and p.parent != d]
    if refs:
        parts += ["---", "", "## Reference files", ""]
        for p in refs:
            rel = p.relative_to(d).as_posix()
            parts += [f"### File: `{rel}`", "", p.read_text(encoding="utf-8").strip(), ""]
    out = DIST / "paste" / f"{d.name}.md"
    out.write_text("\n".join(parts), encoding="utf-8")
    return out


def public_card(card):
    c = {k: v for k, v in card.items() if not k.startswith("_")}
    if card.get("_variant"):
        c["variant_institution_dir"] = card["_dir"].parent.name
    c["zip"] = f"downloads/{card['name']}.zip"
    c["zip_flat"] = f"downloads/{card['name']}-gemini-copilot.zip"
    c["paste"] = f"paste/{card['name']}.md"
    c["source_url"] = None
    return c


def update_readme(cards, cfg):
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    label = {"draft": "draft", "tested-at-origin": "tested at origin",
             "tried-elsewhere": "tried elsewhere", "reviewed": "reviewed", "used-elsewhere": "used elsewhere"}
    rows = ["| Skill | What it does | Runs code | Maturity |", "|---|---|---|---|"]
    for c in sorted(cards, key=lambda c: (not c.get("starter"), c["name"])):
        rows.append(f"| [{c['name']}](skills/{c['name']}) | {c['summary']} | "
                    f"{'Optional' if c['runs_code'] else 'No'} | {label[c['maturity']]} |")
    table = "\n".join(rows)
    new = re.sub(r"<!-- CATALOG:START -->.*?<!-- CATALOG:END -->",
                 f"<!-- CATALOG:START -->\n{table}\n<!-- CATALOG:END -->", text, flags=re.S)
    readme.write_text(new, encoding="utf-8")


def main():
    check_only = "--check" in sys.argv
    cfg = yaml.safe_load((ROOT / "config.yaml").read_text(encoding="utf-8"))
    cards, errors, warnings = validate()
    shared_names = [c["name"] for c in cards if not c["_variant"]]
    errors += principles.validate(shared_names)
    if not check_only:
        forms.sync([c for c in cards if not c["_variant"]])  # skill lists in the issue forms follow the library
        added = community.sync_skill_contributions([c for c in cards if not c["_variant"]])
        if added:
            print("recorded on the community page: " + ", ".join(added))
    errors += community.validate([c["name"] for c in cards]) + community.validate_cards(cards) + community.validate_templates() + workshops.validate(workshops.load()) + install.validate() + reports.validate({c['name'] for c in cards}, community.load()[0])
    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"ERROR:   {e}")
    print(f"{len(cards)} skills, {len(errors)} errors, {len(warnings)} warnings")
    if errors:
        sys.exit(1)
    if check_only:
        return
    for sub in ("zips", "paste"):
        shutil.rmtree(DIST / sub, ignore_errors=True)  # no leftovers from renamed or removed skills
        (DIST / sub).mkdir(parents=True, exist_ok=True)
    for c in cards:
        build_zip(c)
        build_paste(c, cfg)
    (DIST / "catalog.json").write_text(json.dumps([public_card(c) for c in cards], indent=2, ensure_ascii=False, default=str),
                                      encoding="utf-8")
    shared = [c for c in cards if not c["_variant"]]
    variants = [c for c in cards if c["_variant"]]
    update_readme(shared, cfg)
    principles.write_pedagogy(shared_names)
    principles.write_gaps(shared_names)
    website.build_site(shared, variants, cfg, public_card)
    print("built dist/ and docs/")


if __name__ == "__main__":
    main()
