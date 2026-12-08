<p align="center"><img src="assets/logo.svg" alt="AI Skills Without Borders logo" width="160"></p>

# AI Skills Without Borders

**Shared AI skills for medical and biomedical-research educators.**

A community library of *Agent Skills* — packaged instructions that teach an AI assistant to do a specific teaching task well: write learning objectives, build a PBL session, turn a paper into a pre-reading, build a syllabus, check a lesson plan, write exam questions.

Each skill is a folder with a `SKILL.md` file in the open [Agent Skills](https://agentskills.io) format. The same skill works in Claude, ChatGPT (Business, Enterprise, Healthcare, Edu), Gemini, Microsoft 365 Copilot and Claude Code. For plans without skills, every skill also comes as a paste-in version that works in any assistant.

> **New to skills?** Read [what a skill is and how to use one](guide/getting-started.md).

> Founded by educators at the Miriam and Aaron Gutwirth Medical School (Weizmann Institute of Science) and the Icahn School of Medicine at Mount Sinai. Open to every institution.

## The skills

<!-- CATALOG:START -->
| Skill | What it does | Runs code | Maturity |
|---|---|---|---|
| [learning-objectives-designer](skills/learning-objectives-designer) | Extracts, writes, splits, levels and maps learning objectives; produces the numbered objectives table the other skills use. | No | tested at origin |
| [pbl-rbl-session-builder](skills/pbl-rbl-session-builder) | Design partner for case-based PBL and tool-based RBL sessions, with readers, quizzes and intro lectures. | No | tested at origin |
| [reading-material-generator](skills/reading-material-generator) | Turns papers and chapters into session-sized interactive readings with glossary, reflection prompts and self-checks. | No | tested at origin |
| [clinical-case-simulator](skills/clinical-case-simulator) | Plays a patient so students can practice history taking, exam, test ordering and clinical reasoning, then gives a debrief. Comes with 20 cases. | No | draft |
| [clinical-integration-notebooks](skills/clinical-integration-notebooks) | Builds clinical integration sessions for a methods-based course. | No | draft |
| [clinical-note-coach](skills/clinical-note-coach) | Teaches medical learners to write clinical notes that tell a clear patient story and show their clinical reasoning, without writing the note for them. | No | draft |
| [committee-meeting-planner](skills/committee-meeting-planner) | Helps a graduate student plan, run and write up their own thesis committee meeting, from the scheduling poll to the summary of the committee's advice. | No | draft |
| [curriculum-map-builder](skills/curriculum-map-builder) | Builds and maintains a curriculum map that links course goals to module goals, session objectives and assessment items, and checks that every goal is taught and tested. | No | draft |
| [exam-question-writer](skills/exam-question-writer) | Blueprints and writes objective-aligned SBA, short-answer and data-interpretation items, checked for item-writing flaws. | No | tried elsewhere |
| [integrative-jigsaw-builder](skills/integrative-jigsaw-builder) | Designs a ready-to-run integrative jigsaw activity from any source material, building from an authentic challenge to the expert topics. | No | draft |
| [journal-club-planner](skills/journal-club-planner) | Helps a student prepare to present a research paper at journal club. | No | draft |
| [leadership-communication-meeting-organizer](skills/leadership-communication-meeting-organizer) | Helps faculty or student leaders organize and run a structured meeting where everyone takes a role, speaks and gives feedback to practice leadership communication. | No | draft |
| [lesson-format-checker](skills/lesson-format-checker) | Checks lesson plans and Jupyter assignment notebooks against a house-style profile and applies only approved fixes. | Optional | tested at origin |
| [mdphd-calendar-builder](skills/mdphd-calendar-builder) | Helps MD-PhD program directors and administrators build one complete calendar for their program. | No | draft |
| [mentor-compact-creator](skills/mentor-compact-creator) | Builds a two-layer mentoring compact: a shared program layer written once, and a one-page agreement each mentor and trainee add on top. | No | draft |
| [mstp-t32-planner](skills/mstp-t32-planner) | Helps MD-PhD program directors and administrators pull together everything needed for an NIGMS Medical Scientist Training Program (MSTP) T32 application, new or renewal. | No | draft |
| [plain-language-writer](skills/plain-language-writer) | Writes or edits teaching text so it is clear and sounds human, with before-and-after changes for your approval. | No | draft |
| [syllabus-builder](skills/syllabus-builder) | Builds or updates a syllabus from partial course material, with an evidence-based (E/P/X) map to any competency framework. | Optional | tested at origin |
| [thesis-lab-navigator](skills/thesis-lab-navigator) | Helps a graduate or MD-PhD student plan rotations and choose a thesis lab. | No | draft |
<!-- CATALOG:END -->

The skills work together around one shared artefact — the **objectives table**:

```
learning-objectives-designer ──► objectives table (O1, O2, …)
        │
        ├──► syllabus-builder          (places objectives, maps competencies)
        ├──► pbl-rbl-session-builder   (sessions serve objective IDs)
        ├──► reading-material-generator(readings serve objective IDs)
        ├──► exam-question-writer      (one item = one objective ID)
        └──► lesson-format-checker     (lesson plans list objective IDs)
```

## Install

The install steps for each tool are on the [Skills page](https://ai-skills-without-borders.github.io/skills/skills.html#install), with links to each tool's help pages. They are written once, in [guide/install.yaml](guide/install.yaml), which also feeds the skill pages and the workshop handouts and slides.

- **Claude, ChatGPT:** download the skill's ZIP and upload it in the tool's Skills settings.
- **Gemini, Microsoft 365 Copilot:** download the skill's "ZIP for Gemini and Copilot" (these tools want `SKILL.md` at the top of the ZIP) and upload it.
- **Claude Code:** `/plugin marketplace add ai-skills-without-borders/skills` then `/plugin install ai-skills-without-borders@ai-skills-without-borders`
- **Any assistant, any plan:** copy the skill's paste-in version into a new chat.

## Principles

Every skill in this library:

1. **Never invents** sources, citations, figures, names, dates or framework wording. Missing → a visible placeholder or a question.
2. **Treats the educator as the expert.** It proposes; the educator approves. Competency mappings are proposals — the AAMC asks that no external competency set be used without faculty review.
3. **Is transparent about AI use.** Outputs carry a one-line AI-assistance statement in the institution's wording.
4. **Protects privacy.** No identifiable patient or learner data, ever.
5. **Is tool-agnostic.** Nothing depends on one AI product. Skills that run code say so and degrade gracefully where code can't run.
6. **Is evidence-labelled.** Each skill's card says where it has been tested and by whom (see [GOVERNANCE.md](GOVERNANCE.md)).

These align with the AAMC *Principles for the Responsible Use of AI in and for Medical Education*.

## Pedagogical foundations

Every rule in the skills is traceable to research, a professional standard, or — labelled honestly — local teaching practice. See **[guide/pedagogy.md](guide/pedagogy.md)** for the principles (constructive alignment, levelled objectives, competencies and entrustment, PBL, productive failure, cognitive load, retrieval practice, item-writing quality, assessment validity, responsible AI), where each appears, known limits, and full references. Each skill also carries its own `references/pedagogical-basis.md`.

## Contribute

- **Used a skill?** File a [usage report](community/usage-report.md) — it's the most valuable contribution. It tells others where a skill works.
- **Have a skill?** See [CONTRIBUTING.md](CONTRIBUTING.md). You don't need to know GitHub: send it through the submission form and a maintainer will add it.
- **Running a workshop?** Use the [round-table protocol](community/roundtable-protocol.md).

## Repository layout

```
skills/<skill>/SKILL.md      the skill (what the AI reads)
skills/<skill>/card.yaml     the skill card (maturity, testing, authors)
skills/<skill>/references/   detail the skill loads on demand
frameworks/                  how to supply a competency framework
community/                   usage reports, review checklist, workshop protocol
guide/                       getting started, install guide, pedagogical foundations
variants/                    institutional versions of skills
docs/                        the website (built by tools/build.py — don't edit by hand)
dist/                        built ZIPs and paste-in versions (generated)
tools/build.py               validates skills and builds dist/ and the site
```

## Founders

- **Amit Shraga, PhD** — Head of Data Science Tools and Chair of the AI & Digital Tools Committee, The Miriam and Aaron Gutwirth Medical School, Weizmann Institute of Science
- **Talia H. Swartz, MD, PhD** — Senior Associate Dean for MD-PhD Education, Professor of Medicine (Infectious Diseases) and Director of the MD-PhD Program, Icahn School of Medicine at Mount Sinai

## License

Skill content: [CC BY 4.0](LICENSE). Scripts: [MIT](LICENSE-CODE). Cite the library with [CITATION.cff](CITATION.cff); each release gets a DOI via Zenodo.

## Disclaimer

This is a community library. Each skill is maintained by its contributors, who are responsible for its content; the founders, maintainers and their institutions do not endorse or take responsibility for contributed skills or for AI outputs produced with them. Skills are provided as they are, without warranty, under the licence on each skill. Review every AI output, follow your institution's policies, and never enter patient or identifiable learner data. Nothing here is medical, legal, regulatory or financial advice. To report a problem, [open an issue](https://github.com/ai-skills-without-borders/skills/issues/new?template=problem.yml).
