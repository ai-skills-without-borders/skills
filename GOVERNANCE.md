# Governance

How skills enter the library, how their maturity is labelled, and who decides.

## Roles

- **Maintainers** — merge changes, run releases, keep the catalog honest. Currently: Amit Shraga, PhD (The Miriam and Aaron Gutwirth Medical School, Weizmann Institute of Science; GitHub `mmmmpf`) and Talia H. Swartz, MD, PhD (Icahn School of Medicine at Mount Sinai; GitHub `taliaswartz`). [`CODEOWNERS`](.github/CODEOWNERS) asks them for review automatically. The list grows with founding institutions.
- **Skill maintainer** — the person responsible for one skill: answers issues, updates it when tools change. Named in its `card.yaml`.
- **Reviewers** — educators from an institution *other* than the skill's origin, who test and review a skill using [community/review-checklist.md](community/review-checklist.md).
- **Contributors** — anyone who submits a skill, a fix, a profile, or a usage report.

## Maturity levels

Every skill card has a `maturity` field. It describes evidence, not opinion.

| Level | Meaning | Required evidence |
|---|---|---|
| `draft` | Written or generalized, not yet used in this form | Passes `tools/build.py` validation |
| `tested-at-origin` | Its output used at the origin institution (teaching, preparation or a trial) | An `evidence` line on the card, shown on the skill page: where it was used, who tested it, in which tools, and when |
| `tried-elsewhere` | Its output used at another institution in a trial or while preparing teaching | A usage report from another institution saying the output was used, as-is or after edits |
| `reviewed` | Tried elsewhere **and** independently reviewed | A completed review checklist by a reviewer from another institution |
| `used-elsewhere` | Top level: its output used in real teaching, with learners, at another institution | A usage report from another institution saying so (it need not have been reviewed first) |

A skill moves up only with the evidence attached (linked in `used_at` or `reviewers`). It moves down if a tool change breaks it — set `tested_in.<tool>: broken` and open an issue.

## Testing per tool

`tested_in` records, per tool: `untested`, `works`, `works-with-limits` (explain in the usage report), or `broken`. Tools: `claude`, `chatgpt`, `gemini`, `copilot` (add others as needed). Skills that run code must say what happens in tools that can't run it.

## Card fields

| Field | Meaning |
|---|---|
| `name` | Folder name and `SKILL.md` name — must match |
| `title`, `summary` | Shown in the catalog |
| `version` | Semantic version of the skill: patch = wording fix, minor = new capability, major = changed inputs/outputs |
| `tasks` | What educators search for ("Write exam questions") |
| `users` | Who uses the skill: one or more of `educators`, `learners`, `program-staff` |
| `audience`, `inputs`, `outputs` | Who it's for in more detail, what it needs, what it produces |
| `runs_code` | Whether any step runs scripts |
| `maturity`, `tested_in`, `last_tested`, `evidence` | Evidence (see above). `evidence` is one plain sentence saying how the claims were established |
| `used_at` | Institution ids from `community/contributors.yaml` where the skill was used and that agreed to be listed |
| `frameworks` | Frameworks it works with |
| `origin_institution`, `derived_from` | Where it came from |
| `maintainers`, `reviewers` | People, each written as `Name (Institution)` |
| `license` | Always CC-BY-4.0 for content |
| `starter` | In the starter set shown first on the catalog |

## Recording contributions

Every contribution is recorded with the contributor's institution and country, so the community can see where its knowledge comes from. The issue forms ask for both, and pull requests state them in the description.

When a contribution is merged or a report is received, the approving maintainer adds it to [`community/contributors.yaml`](community/contributors.yaml): the date, the type (new skill, improvement, variant, usage report or review), the institution and the skill. Only contributions to skills are recorded; other work on the project is not. A new institution is added there once, with its country and approximate location. A person's name is recorded only if they ticked "credit me by name". The [community page](https://ai-skills-without-borders.github.io/skills/community.html) is generated from this file, and the build checks that every entry names a known institution.

## How changes are approved

One approval is enough. The automatic checks catch format problems, and the maturity label tells users how well tested a skill is, so a change never has to wait for a committee.

| Change | Who approves | Needed |
|---|---|---|
| Any change to a shared skill, or a new skill | One maintainer (the skill's maintainer or a library maintainer) | Automatic checks pass. New skills start as `draft` |
| Institutional variant | One maintainer from that institution, or a library maintainer | Automatic checks pass |
| Maturity upgrade | One library maintainer | The evidence linked in the card (usage reports; for `reviewed`, one completed review) |

Reviews by other institutions are welcome at any time. They raise a skill's maturity label; they never block a change.

Every pull request runs `tools/build.py --check` automatically. Approvals are recorded on the pull request; `.github/CODEOWNERS` routes review requests to the right people.


**Automatic publishing.** New skills submitted through the "New skill" form follow a hybrid rule:

- **Known contributors** are published automatically as Draft: the maintainers listed under `auto_publish` in `config.yaml`, and anyone with an accepted contribution recorded under their GitHub username in `community/contributors.yaml`. The form is turned into a skill folder, checked, published and the issue closed.
- **First-time contributors** get a pull request prepared automatically, and the maintainers are asked to review it, which sends them an email. One approval and a merge publish it, and make the author a known contributor.
- A maintainer can require approval for a particular user again by adding them to `no_auto_publish`.

Anyone can follow new skills through the site's feed (`feed.xml`) or by watching the repository.

## Editing paths for contributors

- **Suggest** a change in plain words with the *Suggest a change* issue form — no GitHub editing needed.
- **Edit** a skill file directly with GitHub's *Edit* button. GitHub creates a copy (fork) and a pull request for you; nothing changes until it is approved.
- **Adapt** for your institution: configure first (frameworks, profiles, templates), then propose a shared improvement, and only then create a variant (see `variants/README.md`).
- **Endorse** a skill after testing it with the *Review or endorse* issue form.

## Decisions

Maintainers decide by consensus. Disagreements about a skill's content go to its skill maintainer first. Changes to these rules are proposed as a pull request and stay open for at least two weeks.

## Releases

Releases are tagged `vYEAR.MONTH` (e.g. `v2026.12`). Each release is archived on Zenodo with a DOI so authors can cite the exact version they used.

## Issue intake

Every new or edited issue is read by the intake automation (`.github/workflows/intake.yml`):

- **It checks what the issue is from its content**, not only from the form it came through, and corrects the label, telling the contributor why. Blank issues are switched off, so every submission starts from a form.
- **A usage report updates the skill by itself**: the reporting institution is added to `used_at`, the tool to `tested_in`, a sentence with a link to the report to `evidence`, and the maturity level moves up when the form says the skill's output was used, as-is or after edits, (at the skill's own institution, to Tested at origin; at another, to Tried elsewhere after a trial or preparation, or to Used elsewhere after real teaching with learners). A report saying the output was not used never moves it. Reviewed is never set automatically. A report written without the form changes nothing; the contributor is asked to send it through the form, because free text can't say for sure whether the skill's own output was used.
- **Known contributors' reports are published at once**; reports from first-time contributors open a pull request for one maintainer's approval, as new skills do.
- **The skill lists in the forms follow the library**: every build updates them, so contributors pick a skill instead of typing its name.


## Website forms (no GitHub account)

The Share page sends usage reports and new skills through a small Cloudflare Worker (`worker/`), which checks the sender is a person and files the GitHub issue with the label `via-website`. Set-up steps are in `worker/README.md`; the forms switch on when `web_forms` in `config.yaml` is filled in.

- Website usage reports publish automatically. To withdraw one, add the label `withdrawn` to its issue: everything it changed is undone (`community/report-log.yaml` records what each report changed).
- Website skills always open a pull request for one maintainer's approval. A skill can be sent as an uploaded `.skill` or `.zip` file instead of pasted instructions; the Worker keeps the file for 60 days and the automation fetches it from there.
- The forms are built from the GitHub issue forms (`docs/forms.json`), so both stay identical.
