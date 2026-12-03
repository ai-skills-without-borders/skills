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
