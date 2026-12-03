---
name: syllabus-builder
description: Builds or updates a course syllabus from whatever course material exists (complete or partial) and maps the course, with evidence-based rules, to the EPA and competency framework the course leader supplies. Works in the institution's own Word template, letterhead and language. For course leaders in medical, MD-PhD, PhD and biomedical-research programs, any course kind (block, module, longitudinal track, lab course, elective) and any format (lecture, PBL, RBL, TBL, CBL, simulation, labs, journal club). Use whenever someone wants to create, draft, fill in, update or review a syllabus or course outline; map a course, session or assignment to EPAs, competencies or milestones; check which competencies a course covers or where its gaps are; or says "here are my course materials, make the syllabus" — even with only an outline, a few slide decks or a verbal description.
---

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
