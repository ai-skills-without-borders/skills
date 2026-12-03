# Syllabus data — `<course>_data.json`

`scripts/build_syllabus.py` renders this JSON into a .docx. Write the JSON, then run the script — never hand-edit the .docx XML. The JSON, including the framework and layout, is embedded inside the output .docx (`scripts/extract_data.py` gets it back), which is what makes later updates possible.

## The Item type

Most fields are **Items**: either a plain string, or an object

```json
{"label": "optional bold prefix", "text": "content", "tbd": "what is missing", "status": "planned", "source": "S2 slide 4", "sub": [Item, ...]}
```

- `text` only → normal content
- `tbd` only → highlighted placeholder `[TO BE COMPLETED: …]`
- `text` + `tbd` → content followed by a placeholder for the missing part (e.g. a reading with pages unknown)
- `status: "planned"` → appends "(planned)"
- `source` → not rendered; traceability. Always fill it for factual items
- `sub` → nested bullets

## Full structure

```json
{
  "framework": { … },                     // the supplied framework — references/framework-schema.md.
                                          // Added by --framework on the first build, then kept here.
  "layout": {                             // optional — institution template, language, direction
    "order": ["desc", "gen", "sched", "mat", "obj", "grade"],
    "omit": [],                           // blocks the institution's template doesn't have
    "headings": {"desc": "Course Description"},    // the template's own section names
    "labels": {"lo": "After taking this course students should be able to:"},  // any key below
    "extra_sections": [{"heading": "Attendance policy", "after": "grade", "items": [Item]}],
    "direction": "ltr"                    // "rtl" for right-to-left languages
  },
  "meta": {
    "course_title": "",
    "year_semester": "",
    "institution": "",
    "program_stage": "preclinical",       // free text; matches a key of framework.stage_levels if it has them
    "course_kind": "module",              // block | module | longitudinal | elective | lab …
    "parent_block": "",                   // for modules
    "matrix_column": "",                  // column of framework.matrix used for comparison, or null
    "language": "en",
    "template": "institution template file name, or 'default'",
    "letterhead": "letterhead file name, or null",
    "version": 1,
    "last_updated": "YYYY-MM-DD",
    "sources": [{"id": "S1", "name": "overview.pptx", "kind": "slides", "notes": "course leader's outline"}]
  },
  "description": Item,
  "general_info": {
    "credits": Item, "meetings": Item, "director": Item, "administrator": Item,   // any of them may be "omit"
    "instructors": [Item, ...],           // each identified by role
    "location": Item
  },
  "schedule": {
    "rows": [
      {"date": "3 Mar", "time": "09:00–12:00", "location": "Room 101", "activity": "Glomerular filtration", "format": "Lecture", "epas": ""},
      {"date": {"tbd": "date"}, "time": "", "location": "", "activity": "Case tutorial 1", "format": "PBL", "epas": "2.2 (P)"}
    ],
    "rows_tbd": "sessions for weeks 4–6 not yet scheduled",   // optional note under the table
    "other": [Item, ...]
  },
  "materials": {"reading": [Item], "methods": [Item], "digital_tools": [Item], "ai_policy": Item},
  "objectives": {
    "competencies": [{"id": "1", "elements": "descriptor elements from the framework that apply"}],
    "learning_objectives": [
      {"id": "O1", "text": "Interpret urinalysis and serum creatinine results in the context of a clinical case",
       "competencies": ["1", "5"], "epas": ["3.2"], "source": "S1"}
    ],
    "show_tags": true                     // show [O1 · C1, C5 · EPA 3.2] after each objective
  },
  "epas": [                               // the framework's top-level items, whatever it calls them; ids as in the framework
    {"epa": "2", "sub_epas": ["2.1", "2.2"], "level": "E",
     "activities": "Four PBL tutorials",
     "evidence": "Tutor rubric per tutorial; written differential map (tutorial 3)",
     "milestone": "At least one tutor-assessed differential-diagnosis map",
     "supervision_level": "1",            // id from framework.levels; leave out if the framework has none
     "status": "planned"                  // optional
    }
  ],
  "assessment": {"grading_type": Item, "forms": [Item], "feedback": [Item], "criteria": [Item]},
  "ai_statement": Item,                   // optional; rendered at the end
  "internal": {
    "section_status": {"Description": "complete", "Schedule": "partial"},
    "links": [{"sub_epa": "2.2", "level": "E", "activity": "PBL tutorial 3", "source": "S2 p.4", "artifact": "tutor rubric", "status": "planned"}],
    "exposure_only": ["3.1 — test selection discussed in lecture 2, not practised"],
    "cheap_upgrades": ["2.2 PBL tutorials 1–2: add the tutor rubric to make them evidence"],
    "matrix_check": {"expected_found": ["1", "2"], "expected_missing": ["14"], "unexpected_found": ["8"]},
    "gaps": ["Room numbers for all sessions"],
    "open_questions": ["Is the final exam pass mark 60%?"],
    "framework_issues": ["EPA 7: the source counts its sub-items differently on two pages"],
    "material_issues": ["Draft syllabus and schedule sheet disagree on the order of days 4 and 6"],
    "handoffs": ["PBL tutorials 3–4 not yet written → pbl-rbl-session-builder"],
    "changelog": [{"version": 1, "date": "YYYY-MM-DD", "changes": "First draft from outline + 2 lecture decks"}]
  }
}
```

(Comments above are for explanation — the real file must be valid JSON without comments.) If the framework has no sub-items, `internal.links[]` may use `item` (or `epa`) with the EPA id instead of `sub_epa`.

## `layout.labels` keys

Every word the script writes itself. Override any of them for another language or the institution's wording. Strings may use `{top}`, `{top_plural}`, `{sub_plural_cap}`, `{comp_plural}`, `{level}`, filled from the framework's labels.

- Section headings: `desc`, `gen`, `sched`, `mat`, `obj`, `grade`, `ai` (also settable through `layout.headings`)
- Field labels: `credits`, `meetings`, `director`, `admin`, `instructors`, `location`, `activities`, `other`, `reading`, `methods`, `tools`, `ai_policy`, `comp`, `lo`, `epa`, `epa_table`, `gtype`, `forms`, `feedback`, `criteria`, `milestone`
- Table columns (lists): `sched_cols` (Date, Time, Location, Activity / topic, Format, framework column), `epa_cols` (5 columns)
- Map words: `planned`, `practice`, `evidence`, `legend`, `legend_levels` (uses `{level}` and `{levels}`)
- Placeholders: `tbd`, `tbd_short`, and the `need_*` phrases (`need_title`, `need_year`, `need_desc`, `need_credits`, `need_meetings`, `need_director`, `need_admin`, `need_instructors`, `need_location`, `need_sched`, `need_other`, `need_reading`, `need_methods`, `need_tools`, `need_comp`, `need_lo`, `need_epa`, `need_framework`, `need_activities`, `need_evidence`, `need_gtype`, `need_forms`, `need_feedback`, `need_criteria`)

## Rules the script enforces (as warnings)

- No framework → warning; the competency and EPA parts render as placeholders.
- EPA, sub-EPA, competency and level ids must exist in the framework; each sub-EPA must belong to the EPA it's listed under; objective tags must point to real ids. Ids are compared as strings (`2` = `"2"`).
- `level` must be `"E"` or `"P"` — exposure-only goes in `internal.exposure_only`, never in `epas`.
- 3–5 learning objectives; in English, no objective starting with "understand/know/appreciate/be familiar/learn about". In other languages, check verbs yourself.
- A non-English `meta.language` with no `layout.labels` → warning (headings would stay English).
- Unknown `layout.labels` keys, unknown `layout.order` sections, and blocks missing from `order` but not in `omit`.

Fix every warning or consciously accept it and tell the course leader why.

## What is rendered vs. kept internal

Rendered: title, the six blocks in `layout.order`, extra sections, the AI statement. Headings and column names use the framework's labels ("Domains and milestones…" for a framework of domains).
Not rendered (only in the embedded data and the `--report` markdown): `meta.sources`, `source` fields, everything under `internal`, and the framework itself.

EPA titles, sub-item names, competency names and level wording come from `framework`; elsewhere the data carries ids only.

## Commands

```bash
python scripts/build_syllabus.py data.json out.docx --report report.md \
  [--framework framework.json] [--template institution_template.docx] [--letterhead letterhead.docx]
python scripts/extract_data.py previous_syllabus.docx data.json   # exit 2 = no embedded data
```
`--framework` writes the framework into data.json; leave it out on later rebuilds. Template and letterhead files are not embedded — keep them, and pass them again on every rebuild.
