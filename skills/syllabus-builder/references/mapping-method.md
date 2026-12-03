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
