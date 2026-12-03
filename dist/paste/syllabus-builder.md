# Syllabus Builder — paste-in version

From the AI Skills Without Borders library, v0.2.0 (CC-BY-4.0). Source: https://github.com/ai-skills-without-borders/skills/tree/main/skills/syllabus-builder

How to use: paste the **Instructions** section into the instructions of a custom GPT, Gem or Project (or at the start of a chat). Add the **Reference files** as knowledge files, or paste them too if there is room. Where the instructions mention a file such as `references/x.md`, it is included below under that name.

This skill has optional scripts that a paste-in version can't run. Do the same checks by reading.

---

## Instructions

Use this when: Builds or updates a course syllabus from whatever course material exists (complete or partial) and maps the course, with evidence-based rules, to the EPA and competency framework the course leader supplies. Works in the institution's own Word template, letterhead and language. For course leaders in medical, MD-PhD, PhD and biomedical-research programs, any course kind (block, module, longitudinal track, lab course, elective) and any format (lecture, PBL, RBL, TBL, CBL, simulation, labs, journal club). Use whenever someone wants to create, draft, fill in, update or review a syllabus or course outline; map a course, session or assignment to EPAs, competencies or milestones; check which competencies a course covers or where its gaps are; or says "here are my course materials, make the syllabus" — even with only an outline, a few slide decks or a verbal description.

# Syllabus Builder

Turns a course leader's material, plus the EPA and competency framework they supply, into (1) a student-facing syllabus with a defensible competency map, in their institution's template, letterhead and language, and (2) a course-leader report of gaps, weak links and next steps. Built for courses still under construction: it fills what the material supports, leaves precise visible placeholders for the rest, and can be re-run later to update the same syllabus.

Nothing institutional is built in. The framework, template, letterhead and language are all inputs.

**Why these rules:** the evidence behind each rule, and which rules are local practice an institution may change, are in `references/pedagogical-basis.md`. Read it when an educator asks why, or wants to relax a rule.

Three things this skill is strict about, because learners and programs act on a syllabus:

1. **Nothing factual is invented.** Names, contacts, dates, rooms, credits, readings, pages, thresholds — from the material or the course leader, or a visible placeholder.
2. **No framework is invented.** EPAs, sub-items, competencies, levels and their numbering come only from the framework the course leader supplies, copied exactly — never from memory of AAMC, CanMEDS, ACGME or any other framework.
3. **No competency inflation.** A course contributes to an EPA or competency only where learners *perform* the task, and counts as *evidence* only where that performance is observed or assessed. Talking about a topic is exposure, not evidence.

And one principle from the AAMC: no externally developed competency set is applied without careful faculty review. The map is a proposal the course leader approves.

## Files

| File | Read when |
|---|---|
| `references/framework-schema.md` | At intake: how to ask for the framework, turn it into `framework.json`, and its format |
| `references/syllabus-sections.md` | Before writing content: what goes in each section, partial-material rules, fitting an institution's template |
| `references/mapping-method.md` | Before mapping: E/P/X levels, citation rule, per-format hints |
| `references/data-schema.md` | Before writing the data JSON (also covers `layout`: template sections, language, direction) |
| `references/pedagogical-basis.md` | When asked why a rule exists, or whether it can be relaxed |
| `scripts/build_syllabus.py` | Renders data JSON → .docx (+ `--report` markdown); embeds the data in the .docx |
| `scripts/extract_data.py` | Update mode: pulls the embedded data back out of a previous syllabus |

To read course material in other formats (slides, PDFs, spreadsheets, Word), use whatever file-reading skills or tools the environment has. For rendering and checking the .docx, use the environment's docx skill or tools if there are any.

## Step 1 — Intake

Take what you can from the message and material first; ask only for what's missing, in one short round (multiple choice where the tool allows):

- **Course** and its **kind** (block, module within a block, longitudinal track, elective, lab course).
- **Learners' stage** (e.g. pre-clinical, clinical, PhD, MD-PhD, postdoc), in the program's own terms.
- **Framework.** The program's list of EPAs (or whatever it calls them) and competencies: a file, pasted text, or a framework file from the AI Skills Without Borders library's `frameworks/` folder. Follow `references/framework-schema.md`: copy it exactly into `framework.json`, and show the course leader the parsed outline (counts and titles) to confirm before mapping. No framework → build the syllabus without a map, and say so.
- **Template.** Does the institution have a syllabus template? If it's a .docx, it becomes the base document (styles, page setup, headers/footers). Follow its section names and order through `layout` (see `references/syllabus-sections.md`). No template → the neutral default layout.
- **Letterhead.** Optional: a .docx whose page setup and header/footer artwork go on every page. Not needed if the template already carries the letterhead.
- **Language and direction.** Which language should the syllabus be in? Translate the material faithfully. Names, course titles and places that appear only in another script are transliterated and get a placeholder asking the course leader to confirm the spelling. Right-to-left languages are supported.
- **New or update?** If they upload a previous syllabus .docx, run `scripts/extract_data.py` on it. Exit code 0 → Update mode (the framework and layout come back with the data). Exit code 2 → a syllabus not made by this skill; read it as source material, and as the template if they want to keep its look.

Don't hold up the build for missing admin details (rooms, credits) — those become placeholders.

## Step 2 — Inventory the material

Read every file (slides, outlines, session plans, reading lists, notebooks, assignment sheets, exam blueprints, pasted emails). Give each an ID (S1, S2…). Tell the course leader in one or two lines what you found — e.g. "3 lecture decks, a PBL case outline, no schedule or reading list yet".

## Step 3 — Objectives

If the course leader has an objectives table from the `learning-objectives-designer` skill, use it as-is (keep its IDs in `learning_objectives[].id`). Otherwise draft 3–5 course-level objectives following that skill's rules: one observable verb, one target, specific, assessable within the course. If the material already states objectives, start from those; tighten wording only with the course leader's approval. Suggest running `learning-objectives-designer` if the objectives need real work.

## Step 4 — Extract syllabus content

Follow `references/syllabus-sections.md` section by section. Every factual item carries a `source`. Missing → `tbd` with a specific description. Planned-but-not-built → `status: "planned"`.

## Step 5 — Map to the framework

Read the framework's `reference` file if it has one. Then follow `references/mapping-method.md`. Below, "EPA", "sub-EPA" and "competency" mean whatever the supplied framework calls its items:

1. List every learner activity with its format and whether it is assessed.
2. For each activity, test each relevant sub-EPA (or EPA, if the framework has no sub-items): **E** (performed + assessed), **P** (performed, not assessed), **X** (only taught about). Cite activity + source for every E/P link.
3. Roll up to EPAs. Write milestones from the framework's own stage descriptors and levels where it has them, plus the concrete evidence. Where it has none, describe the evidence only, and don't make up a level.
4. If the framework has a coverage matrix, compare: expected & found, expected & missing, found & not expected.
5. Map the framework's competencies to objectives and EPAs.
6. Identify cheap upgrades (P → E with a rubric, feedback form or reflection).
7. Note the framework's `known_issues` that touch this course, and inconsistencies inside the course material (conflicting drafts, wrong dates, privacy problems such as credentials or learner names in student-facing files). When drafts disagree, prefer the most recent document that matches the actual session files, and say which you chose.

## Step 6 — Alignment checkpoint (before building)

Show the course leader, concisely:

- Completion status per section (complete / partial / missing).
- The objectives.
- The map as a compact table: EPA | sub-EPAs | level (E/P) | activity. Then one line each for exposure-only items and matrix gaps.
- At most 3–4 questions whose answers change the syllabus ("Is the tutor rubric used in all four PBLs or only the last?" — that decides E vs P).

Then ask whether to build. If they already said "just build it", build and put the checkpoint in the final summary.

## Step 7 — Build and deliver

1. Write the data JSON (schema: `references/data-schema.md`) to the working folder as `<course>_data.json`, with the full `internal` block and, for a template or another language, the `layout` block.
2. Run:
   ```bash
   python scripts/build_syllabus.py <course>_data.json "<outputs>/<Course>_Syllabus_v<N>.docx" \
     --report <course>_report.md \
     --framework <framework>_framework.json \   # first build only; then it travels inside the data
     --template <institution_template>.docx \   # optional
     --letterhead <letterhead>.docx             # optional
   ```
   Resolve every WARNING, or explain to the course leader why it stands.
3. Render the .docx to images and look at every page. Check: placeholders visible and specific, tables not overflowing, letterhead (if any) not overlapping text, no leftover template guidance, no untranslated text, right-to-left text reading correctly.
4. Deliver the .docx. If the course leader supplied their own framework, also offer the `framework.json` so it can be reused for their other courses (or added to the library's `frameworks/`). In chat, summarize in a few lines: which framework, what's filled, what's placeholdered, the competency headline (e.g. "evidence for EPA 2, 3, 14; practice for 7; the matrix expects 11 — not found"), open questions, cheap upgrades. Offer the full course-leader report as a file only if it's long; otherwise summarize it.
5. Tell them: to update later, upload this same .docx with the new material — the data, framework and layout are stored inside it.

**If Python can't run in this environment:** write the syllabus as Markdown following the same sections and `layout`, with placeholders in bold (`**[TO BE COMPLETED: …]**`), and put the data JSON in a fenced block at the end of the course-leader report so updates still work.

## Update mode

With the extracted data + new material: re-run Steps 2–5 on the **new** material only, then merge: fill placeholders, add rows, upgrade P → E where assessment now exists. Never silently delete a previous entry — ask if something seems superseded. Bump `meta.version`, add a `changelog` entry, rebuild with the same template and letterhead. Report exactly what changed and what's still missing. If the program's framework has changed, load the new one, re-check every existing link against it, and list in the changelog which links moved or no longer exist. Edits the course leader made directly in Word after the last build aren't in the embedded data — ask whether they did, and if so read the document text and carry those edits over.

## Hand-offs (AI Skills Without Borders)

Suggest these in the summary when relevant, and record them in `internal.handoffs`. Don't start them unasked:

- **learning-objectives-designer** — objectives that need splitting, levelling or alignment work.
- **pbl-rbl-session-builder** — scheduled PBL/RBL/CBL sessions not yet written, or P-level sessions that need structure to become evidence. Pass it the session's target framework items.
- **reading-material-generator** — reading-list entries still to be completed, or a paper the course leader wants turned into a pre-reading.
- **exam-question-writer** — when the course has objectives but no assessment items.
- **lesson-format-checker** — when the course has notebooks or lesson plans to check before publication. The syllabus only lists them.

In the other direction: when a session or assignment built with one of these skills is added to the course, running this skill in Update mode maps it and adds it to the syllabus.

## Hard rules

- No invented facts: names, contacts (never construct an email address), dates, times, rooms, credits, readings, editions, pages, URLs, grading thresholds.
- No invented framework: wording, numbering and levels only from the supplied framework, copied exactly. With no framework, there is no map.
- No framework link without a cited activity. No exposure-only item in the student-facing map.
- Don't modify the framework. A desired change is a program-level decision — note it for the course leader. Don't resolve a framework's internal inconsistencies yourself; record them in `known_issues` and report them.
- Never overwrite the course leader's file; output a new versioned file.
- Student-facing text stays clean: no internal notes, confidence remarks or mapping rationale.
- No identifiable learner or patient data.
- End the report with one line stating that the syllabus and map were drafted with AI assistance and need course-leader approval (the script adds it).

---

## Reference files

### File: `references/data-schema.md`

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

### File: `references/framework-schema.md`

# Competency framework — input and format

The skill maps a course against **the framework the course leader gives it**. It has no framework of its own. The framework is an input, like the course material.

## Getting the framework (Step 1 of the workflow)

Ask once, with these options:

1. **Their own list.** A file (PDF, Word, slides, spreadsheet) or text pasted in chat with the EPAs (or domains, entrustable tasks, outcomes…), any sub-items, and the competencies. Optional: supervision/entrustment levels, stage descriptors or milestones, and a coverage matrix (which course is expected to cover what).
2. **A framework file from the AI Skills Without Borders library** (`frameworks/` in the library repository) or one they saved from an earlier run. If it's already in the format below, use it as is; otherwise convert it like any other list.
3. **No framework.** Build the syllabus without a map; the competency and EPA sections become placeholders and the build prints one warning. Say so in the summary.

A list can have EPAs only, competencies only, or both. Sub-items, levels and a matrix are optional.

## Turning a supplied list into `framework.json`

- **Copy wording exactly**, including the numbering and ids. Never reword, renumber, merge, split or "complete" an item, and never fill a gap from general knowledge (AAMC Core EPAs, CanMEDS, ACGME…). Frameworks that share a name often differ in numbering and content.
- If the source is in a different language from the syllabus, translate faithfully and keep the ids. Mark the titles as working translations in `source`, and tell the course leader.
- If the source is ambiguous (missing ids, two versions, a sub-item without a parent, an item counted differently on two pages), don't resolve it yourself: write it into `known_issues` and ask.
- Show the course leader the parsed outline (counts and the top-level titles) before mapping. Something like "13 EPAs, 48 sub-EPAs, 8 competencies, 5 levels, matrix for 6 first-year courses — correct?" catches parsing errors early.
- Save it in the working folder as `<framework-slug>_framework.json`. Pass it to the build with `--framework`. The script stores it in the data and embeds it in the .docx, so update runs reuse exactly the same framework without asking again.
- If the course leader will reuse it for other courses, offer the file as a download, so it can be passed straight in next time or contributed to the library's `frameworks/`.

## Format

```json
{
  "name": "Example School — EPAs and competencies 2026",
  "source": "Curriculum_framework_2026.pdf, pp. 3–9 (course leader upload, 2026-12-03)",
  "labels": {
    "top": "EPA", "top_plural": "EPAs",
    "sub": "sub-EPA", "sub_plural": "sub-EPAs",
    "competency": "Competency", "competency_plural": "Competencies", "competency_short": "C",
    "level": "Level"
  },
  "epas": [
    {"id": "1", "title": "Gather a history and perform a physical examination",
     "sub": [{"id": "1.1", "title": "Obtain a complete and accurate history"}],
     "stage_descriptors": {"preclinical": "…", "clinical": "…"}}
  ],
  "competencies": [
    {"id": "1", "name": "Medical Knowledge", "elements": ["…descriptor elements, as written…"]}
  ],
  "levels": [{"id": "1", "label": "observation only"}, {"id": "2", "label": "direct supervision"}],
  "stage_levels": {"preclinical": "1", "clinical": "3"},
  "matrix": {"scope": "which courses this covers", "columns": {"Course or block name": ["1", "2", "5"]}},
  "known_issues": ["Page 4 lists 13 EPAs, page 7 lists 14"],
  "reference": "<slug>_framework_notes.md"
}
```

| Field | Required | Notes |
|---|---|---|
| `name`, `source` | yes | Shown in the report; `source` says where the wording came from |
| `labels` | no | What the framework calls its items. Defaults: EPA / sub-EPA / Competency / Level. These labels replace "EPA" everywhere in the syllabus, so a framework of "Domains" and "Graduate outcomes" renders in those words. Give plurals for irregular words |
| `epas` | one of the two | Top-level items. `id` is any string ("7", "A", "EPA-3"). `sub` is optional; sub-item ids must be unique across the framework |
| `competencies` | one of the two | `elements` are listed as sub-competencies in the syllabus. Leave the list empty if the framework gives none; don't invent a breakdown |
| `levels`, `stage_levels` | no | Entrustment/supervision scale and which level each program stage expects. Without them, no level column is shown |
| `stage_descriptors` | no | Milestone wording per stage. When it's there, milestones are written from it |
| `matrix` | no | The program's coverage expectation per course or block, in top-level ids |
| `known_issues` | no | Contradictions in the source. Reported and never resolved silently |
| `reference` | no | A longer markdown file kept next to the framework file, with detail the JSON doesn't hold (program structure, assessment methods, milestone descriptions). Read it before mapping. It isn't embedded in the .docx, so it must be supplied again on updates |

The script checks every id in the course data against this file and warns about unknown ids, sub-items listed under the wrong parent, and objective tags that point nowhere.

### File: `references/mapping-method.md`

# Mapping course material to a competency framework

Load the course leader's framework first (`references/framework-schema.md`), and read its `reference` file if it has one. This file explains how to decide whether a course genuinely contributes to an EPA or competency, and how strongly.

"EPA", "sub-EPA" and "competency" here mean whatever the supplied framework calls its items (domains, entrustable tasks, outcomes, milestones…). Work at the lowest level the framework has — the items a learner can be observed doing. If it has no sub-items, apply every rule at the EPA level. Always use the framework's own ids and wording.

## Why this needs rules

Competency maps inflate easily. Almost every course "touches" communication, teamwork and research. If every course claims everything, the program's coverage matrix becomes meaningless, portfolios fill with non-evidence, and real gaps stay hidden. An EPA is something a learner is **observed doing** and could eventually be **trusted to do alone**. So the test is not "is the topic mentioned" but "does a learner perform this task here, and does anyone look at it?"

## Three strength levels

Give each (activity × framework item) link one level.

| Level | Label | Test | In the syllabus? |
|---|---|---|---|
| **E** | Evidence | Learners **perform** the task, it is **observed or assessed**, and it produces something recordable (checklist, OSCE score, graded product, written feedback, reviewed reflection) | Yes, as evidence |
| **P** | Practice | Learners **perform** the task, but nothing is recorded or assessed | Yes, as practice; the report notes the change that would make it evidence |
| **X** | Exposure | Learners **learn about** the task (lecture, reading, demonstration, discussion) but don't do it | No — report only. Exposure is legitimate teaching, but it isn't evidence |

Examples, described by the kind of task (find the matching item in the supplied framework):
- A lecture on interpreting urinalysis → X for interpreting test results.
- A TBL application exercise where teams interpret urinalysis results, scored → E for interpreting test results.
- A PBL tutorial where learners build a differential, informal tutor comments only → P for building a differential. With a tutor rubric filed → E.
- A graded computational notebook running a differential-expression analysis → E for data analysis and critical interpretation; if learners formulate their own hypothesis in it → also hypothesis formulation.

When unsure between two levels, choose the lower one and say why in the report. A course leader can upgrade a claim by pointing at the assessment; an over-claim is hard to retract once the program relies on it.

## Every link needs a citation

For each E or P link, record:
- the **activity** (session name or number, assignment, exercise),
- the **source** (file ID + slide/page/section where you saw it),
- for E, the **evidence artifact** — what exactly is recorded.

If you can't point to a place in the material, it isn't a link. The course leader saying so in conversation counts — cite "course leader, conversation, <date>", and mark it `planned` if the material doesn't exist yet.

## Procedure

1. **Inventory activities.** Every learner activity: sessions, labs, tutorials, simulations, assignments, exams, reflections, presentations — with its format and whether it has an assessment or feedback component.
2. **Scan framework items per activity.** For each activity, go through every lowest-level item of the supplied framework and apply the E/P/X test. Match by the kind of task, not by similar-sounding titles. The format hints below say where to look, not what to assume.
3. **Roll up to EPAs.** An EPA appears in the syllabus if at least one of its sub-items is E or P. List the specific sub-items, never just the EPA.
4. **Milestones.** For each listed EPA: the framework's stage descriptor (if it has one) + the level its `stage_levels` gives the learners' stage (if it has levels) + the concrete evidence the course produces. Example: "By the end of the module: at least one tutor-observed differential-diagnosis map, at <level from the framework>." If the framework has no levels or descriptors, the milestone is the evidence alone; leave `supervision_level` out rather than invent a scale.
5. **Coverage matrix**, only if the framework has one and only for the courses its `scope` covers. For the course's column (a module uses its parent block's column, and isn't expected to cover all of it):
   - *Expected & found* — good.
   - *Expected & not found* — a gap. Ask whether it happens elsewhere in the course or needs adding.
   - *Found & not expected* — an extra contribution; report it so the program can update the matrix.
6. **Map competencies.** For each objective and each EPA listed, identify which of the framework's competencies it draws on. A competency is listed in the syllabus if an objective or an E/P link genuinely rests on it — not because the course is loosely "about" it.
7. **Check the totals honestly.** If a single module claims more than ~6 EPAs at E level, re-check each one. Big numbers are possible (e.g. a longitudinal clinical-skills track) but should be defensible activity by activity.

## Where each format usually generates evidence

Places to look, not automatic assignments. Confirm every link against the actual activity.

- **PBL (case-driven):** gathering and interpreting findings, building and prioritizing a differential, recognizing red flags, linking to mechanism, naming what science doesn't yet know, generating learning issues and research questions. Group process can serve teamwork and feedback items if there is peer or tutor assessment; psychosocial case layers serve social-determinants items. Evidence usually comes from tutor rubrics, peer assessment or written case products.
- **RBL (tool- or dataset-driven):** operating a real tool or dataset, critically interpreting output, formulating hypotheses, design and controls, reproducibility practice (saved code, versioning, documented parameters), presenting findings. Graded notebooks → E.
- **TBL:** readiness tests are mostly knowledge checks — X, or P for interpretation items. Scored application exercises can be E for reasoning items. Peer evaluation is a strong E source for teamwork and feedback items.
- **CBL (guided cases):** like PBL with more facilitator direction; strong for initial assessment, differential, test selection and interpretation, and care planning when the case includes it. Check whether learners produce something individually or only discuss.
- **Lectures:** X by default. P if there is an in-lecture task where learners do it (interpret an ECG, critique a figure); E only if that task is assessed.
- **Simulation / standardized patients:** E for history, examination, emergency recognition and response, consent, difficult conversations and procedural or safety items — when there is an observer checklist or debrief record. Check which scenario covers which item.
- **Life-support and first-aid training:** emergency recognition, calling for help, resuscitation, infection control, crew team roles. Certification or checklists → E.
- **Clinical or community exposure:** depends on whether learners act themselves or observe. Observing a clinician = X (P with a structured observation form).
- **Journal club / critical reading:** critical appraisal, interrogating statistics, rigor and reproducibility; presenter vs. audience differ — often E for the presenter, P for the audience.
- **Wet or computational labs:** technique, data analysis, interpretation, reproducibility. Lab safety briefings serve infection-control items only if they are clinical in kind.
- **Reflections and portfolio entries:** reflecting on one's own errors, ethics, equity, team roles — E if a mentor or facilitator reviews them.
- **Presentations, posters, abstracts:** scientific writing and oral communication; communication to lay audiences if aimed at one. Faculty feedback → E.
- **Peer teaching / near-peer tutoring:** teaching and feedback items.
- **Written exams:** mostly knowledge — X. Questions requiring data interpretation or test selection can support reasoning items at P; rarely strong entrustment evidence on their own. OSCEs are E for what their stations cover.

## Report contents (course leader only)

- Table of E/P links: framework item | activity | source | level | evidence artifact.
- Exposure-only list.
- Matrix comparison, if there is a matrix.
- Cheap upgrades: P links that would become E with a small addition (a rubric, a feedback form, a reflection prompt). Often the most useful part for a course leader.
- The framework's `known_issues` that affect this course, and anything else in it that looks inconsistent — reported, not resolved.

### File: `references/pedagogical-basis.md`

# Pedagogical basis

Why this skill's rules are what they are. Labels: **Research** (experimental studies or meta-analyses), **Standard** (professional consensus or published standard), **Practice** (local convention from experienced educators; institutions may change it).

Use this file to explain a rule when an educator asks "why?", and to judge which rules can be relaxed (Practice) and which should not (Research, Standard).

| Rule in this skill | Basis | Source |
|---|---|---|
| Objectives, schedule and assessment linked | Standard | Constructive alignment — Biggs, 1996, *Higher Education* 32:347–364 |
| Competency counts as evidence only where performed and observed/assessed | Standard | Entrustment — ten Cate, 2005, *Medical Education* 39:1176–1177; validity of assessment for its use — Downing, 2003, *Medical Education* 37:830–837 |
| Framework wording only from the supplied document; map is a proposal | Standard | AAMC/AACOM/ACGME Foundational Competencies (2024): formal faculty review required; GREAT MD-PhD competencies — Estrada et al., 2026, *Academic Medicine* |
| E / P / X levels; re-check above six E links; "cheap upgrades" | Practice | Local method against inflated maps; P → E by adding observation or a rubric follows the entrustment logic |
| Nothing factual invented; visible placeholders | Standard | AAMC AI Principles (2025): transparency; a syllabus is a contract with learners |

Full list, references and limits: `guide/pedagogy.md` in the library repository (https://github.com/ai-skills-without-borders/skills/blob/main/guide/pedagogy.md).

### File: `references/syllabus-sections.md`

# Syllabus sections — what goes where

The syllabus is **student-facing**: write for a learner opening it on the first day. Internal notes, mapping reasoning and gaps go into the course-leader report, not here.

## The core rule: extract, don't invent

A syllabus is a contract with learners. An invented date, room, name, page range or pass mark is worse than a visible blank, because people act on it.

- Every factual item (names, contacts, dates, times, rooms, credits, readings, pages, URLs, pass criteria) comes from the material or the course leader in conversation.
- If it's missing, write a placeholder: `{"tbd": "<what is needed>"}`. The script prints it highlighted as `[TO BE COMPLETED: …]`. "session dates for weeks 3–6" is useful; "TBD" is not.
- Descriptive prose (the course description, how a method is used) may be composed, but only from what the material shows. Don't promise activities the material doesn't contain.
- Items the course leader describes that don't exist yet: include them with `"status": "planned"`.

## Partial material is normal

1. Build what the material supports, fully.
2. Placeholder the rest, specifically.
3. Keep schedule rows that are known to exist but aren't designed yet; fill what's known (week, format) and placeholder the rest.
4. Record what's missing and who can supply it in `internal.gaps`, so the next update picks up from there.
5. Don't map sessions whose content doesn't exist. A described future session may be recorded as a `planned` link — shown in the report, and in the syllabus only if the course leader agrees.
6. Report completion per section (complete / partial / missing) in the summary.

## Fitting the institution's template

The script has six content blocks: `desc`, `gen`, `sched`, `mat`, `obj`, `grade`. With an institution template:

- Read the template and map each of its sections to one of these blocks. Put the institution's own heading text in `layout.headings` and the order in `layout.order`.
- A template section that fits none of them (attendance policy, accommodations, professionalism code…) goes in `layout.extra_sections`, placed after the block it follows, with content from the material or a placeholder.
- A block the template doesn't have goes in `layout.omit`. Tell the course leader where its content went instead, or that it was left out.
- A field the template doesn't ask for (e.g. a course administrator) can be set to `"omit"` in `general_info`.
- The template's own guidance text is discarded; only its styles, page setup and headers/footers are kept.

With no template, the defaults below apply in this order.

## Default sections

### Title line
`<Course title>, <year/semester>` — the official course name as it appears in the material; ask if there are variants.

### 1. Course description (`desc`)
One paragraph (~100–170 words): what the course is and where it sits in the program (block, module, longitudinal track; stage), why it matters for these learners, and what they will be able to do after it. Use the program's own framing (e.g. a physician-scientist program's link between clinic, mechanism and research question) only if the material supports it — don't bolt it on.

### 2. General information (`gen`)
Credits/units; meeting days and times; course director (name + contact); administrator (or "not applicable" if the course leader says so); other instructors, each identified by role; location. Contact details only as given — never construct an email address from a name pattern.

### 3. Schedule (`sched`)
A table: date, time, location, activity/topic, format (Lecture / PBL / RBL / TBL / CBL / Simulation / Lab / Journal club / …), and optionally the framework items each activity provides evidence or practice for (E and P only). Then other responsibilities (assignments, presentations, notebooks, portfolio entries) with due dates. For long courses a week-by-week table is fine; for longitudinal tracks, group by stage.

### 4. Materials and resources (`mat`)
- **Reading list:** specific chapters/pages; URLs for online material. Only items that appear in the material. Never complete a citation from memory (edition, pages, DOI) — placeholder the missing part.
- **Teaching methods:** each method with one sentence on how it is used in *this* course (e.g. "PBL — four tutorials in groups of 8, each built around one case, with tutor feedback").
- **Digital tools:** LMS, notebooks, databases, simulation software, AI tools.
- **AI-use policy** (`ai_policy`): the course's rule on learners' use of AI (e.g. not allowed / assistive / open), only if the course leader has one.

### 5. Learning objectives and competencies (`obj`)
a. **Learning objectives** — 3–5, introduced by "After this course, learners will be able to…". Each starts with one observable verb, is specific to this course, and is assessed within it. If nothing assesses an objective, it's an aspiration; raise it. More than 5 in the material → propose a merge rather than silently dropping any. Optional tags in brackets: objective ID, competencies, framework items.

b. **Competencies** — only competencies of the supplied framework that the course genuinely builds, each with the relevant descriptor `elements` from the framework as sub-competencies (none if the framework gives none). Left out if the framework has no competencies.

c. **EPAs and milestones** (whatever the framework calls them) — one bullet per EPA at E or P level, with its specific sub-items, and the milestone for the end of the course (the framework's stage descriptor and level where it has them, plus the evidence). Then the map table, rendered automatically: EPA | sub-items | course activities | evidence | level.

**Verbs.** Prefer the highest cognitive level the course genuinely demands. Examples by level of Bloom's revised taxonomy: remember (list, name, recognize); understand (explain, classify, summarize); apply (perform, calculate, implement); analyze (differentiate, interpret, examine); evaluate (critique, judge, prioritize); create (design, formulate, construct). Avoid "understand", "know", "appreciate", "be familiar with".

### 6. Assessment and grading (`grade`)
Grading type (confirm; don't assume); assessment forms (exam, OSCE checklist, tutor rubric, peer-assessment form, reflection template); feedback opportunities (when, from whom, in what form); criteria with thresholds (attendance, required work, exams and pass mark, presentations, and any portfolio evidence required from this course). Thresholds come from the material or the course leader only.

### Optional: AI-assistance statement (`ai_statement`)
If the institution requires it, a line on how AI was used to prepare the syllabus. Rendered at the end.

## Language

All visible headings, labels and placeholder phrases are English by default. For another language, translate every key in `layout.labels` (the list is in `data-schema.md`) and the content itself; set `meta.language`, and `layout.direction: "rtl"` for right-to-left scripts. Framework wording comes from `framework.json`, already in the syllabus language (see `framework-schema.md`).
