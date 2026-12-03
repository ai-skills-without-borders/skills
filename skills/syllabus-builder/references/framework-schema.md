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
