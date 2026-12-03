# Integrative Jigsaw Builder — paste-in version

From the AI Skills Without Borders library, v0.1.0 (CC-BY-4.0). Source: https://github.com/ai-skills-without-borders/skills/tree/main/skills/integrative-jigsaw-builder

How to use: paste the **Instructions** section into the instructions of a custom GPT, Gem or Project (or at the start of a chat). Add the **Reference files** as knowledge files, or paste them too if there is room. Where the instructions mention a file such as `references/x.md`, it is included below under that name.

---

## Instructions

Use this when: Designs a ready-to-run integrative jigsaw activity from any source material (book chapter, journal papers, review, case, dataset) for any course, using a challenge-first design: topics, guiding questions, handouts, timing, IKI rubric.

# Integrative Jigsaw Builder

Builds a complete, ready-to-run integrative jigsaw activity from whatever source material the user provides: a textbook chapter, one or more journal papers, a review, a clinical case, a dataset, lecture notes, or a mix. It works for any course and institution, and was developed for biomedical and MD-PhD teaching.

It applies the design guide "Design Principles for an Integrative Jigsaw Activity: A Guide for Developers" (Adi Kidron, Dec 2026), which translates interdisciplinary-learning design principles (Kidron & Kali, 2015; Kidron, 2019) to a single phenomenon with topical complexity, even when it is not interdisciplinary. The core idea: **build from the challenge to the topics, never from the topics to the challenge.** Domain and interdisciplinary learning sit on one continuum; in both, the essence is integration between ideas, and the only difference is which ideas are connected.

## Inputs

Ask only for what is missing, in one short message. If the user gives only the material, proceed with the defaults and state your assumptions at the top of the output.

1. **Source material** (required). Any of:
   - Uploaded files (PDF chapter, papers, slides, case text, data description). Read them fully before designing.
   - A reference without the text (e.g., a textbook chapter by number; a DOI). Work from what you reliably know of its structure (chapter and section headings), say so, and ask for the file if the design depends on details you don't have. Never invent section titles, figure numbers or findings.
2. **Learners**: level (e.g., first-year MD-PhD, undergraduates, residents) and what they already know (earlier chapters, lectures, exercises). Needed to ensure novelty (principle 2).
3. **Logistics**: number of students per class, session length, facilitators available. Defaults below.
4. **Angle** (optional): a clinical, research or applied angle the course wants (a disease, a dataset, an experimental decision).
5. **Context for timing** (optional): date/time slot and other presentation-based activities that week (principle 8).
6. **Output language**: default English; follow the user's request.

## Defaults and how to scale them

- Default: 10 students, 180 minutes → 5 topics, one expert pair per topic, two home groups of 5.
- General rule: choose *k* topics (4–6 works best) and *e* experts per topic so that students ≈ *k* × *e*. Make *e* home groups, each holding exactly one expert per topic, so every expert teaches alone. With 2 experts per topic → 2 home groups; with 3 → 3 home groups.
- If the class does not divide evenly, give the extra students to the topics with the heaviest reading, as co-experts who teach together in one home group, and say so.
- Scale the peer-teaching stage to *k* × (explanation 6–8 min + questions 2–3 min) + 5 min buffer; shorten expertise or integration rather than the explanations.
- Students in many programs have AI tools; always include an explicit AI-use policy.

## Hard rules

- **Do not reproduce copyrighted text** from the source (textbook passages, figures, end-of-chapter problems, long paper excerpts). Point students to section headings, page ranges or figure/panel numbers that appear in the provided material, and summarize ideas in your own words.
- **Never invent** citations, papers, DOIs, figure numbers, data or findings. A deepening source you propose but have not verified (by reading it or by search) is marked **[to verify]**.
- Every claim in the facilitator's model answer must be tagged to a specific topic and traceable to the source material.

## Splitting different kinds of material

- **One textbook chapter**: topics usually map to sections, but only after the challenge decides which sections matter. Sections the challenge doesn't need are left out or become the glossary.
- **Several papers**: don't default to "one paper per topic" (that invites a paper-by-paper summary, i.e., multidisciplinarity). Split by what the challenge needs: e.g., mechanism, evidence, method, conflicting result, clinical consequence, each drawing on one or more papers. One paper per topic is fine only if each paper supplies a distinct, irreplaceable component and the removal test passes.
- **A single paper**: topics can be the paper's question, each key experiment or figure, the method, and the limitation or alternative explanation; add background reading for the topic that needs it.
- **A case or dataset plus reading**: the case or data usually becomes the challenge; the readings supply the topics.
- **Mixed material**: list every item, note what each could contribute to the challenge, and drop items that contribute nothing irreplaceable.
- Estimate the reading load per topic (pages or minutes) from the actual material and flag imbalance.

## Translation dictionary (interdisciplinary framework → jigsaw)

| Interdisciplinary framework | In the jigsaw | Role preserved |
|---|---|---|
| Cross-cutting theme | The phenomenon and challenge: an authentic question or problem the material addresses | Gives direction; decides which ideas are relevant |
| Disciplines | Topics or aspects of the phenomenon, one per expert group | Supply different ideas to connect |
| Disciplinary resources | Expert materials: each topic's reading plus one deepening source | Ground the topic in established knowledge |
| Integrative lens | Guiding questions asked of every topic in the same wording | Direct deepening; create a basis for comparison |
| Activity script for learning a discipline | One uniform expert script for all expert groups | Attention goes to content, not to decoding the task |
| Interdisciplinary product | A group integration product | Forces concrete integration; leaves assessable evidence |
| Interdisciplinary norms | Norms of discourse and grounding: every claim rests on a specific topic | Distinguish synthesis from general intuition |
| Disciplinary expert and interdisciplinary facilitator | Content expert and integration facilitator | The first owns accuracy, the second owns connections |
| Interdisciplinary understanding | Integrative understanding of the phenomenon: the material's "big idea" | The whole is greater than the sum of its parts |

## Workflow (eight principles, in development order)

Principles 1–3 correspond to the three core features: goal orientation, grounding and integration. The rest translate them into activity structure.

### 1. Start from the challenge
Write the challenge before splitting the material. Options: a clinical phenomenon, an unexplained research finding, an experimental or design decision, a contradiction between sources.
- Phrase it as an authentic question or problem and present it at the opening, so each expert group learns its topic through the challenge.
- Write one or two sentences, for students, on **why no single topic can answer it**.
- Run the **removal test** explicitly and show it as a table: for each topic, what breaks in the answer if it is removed. If the answer survives without a topic → the topic is redundant or the challenge is weak. If general reasoning answers it without any topic → the challenge is unsuitable. Iterate until it passes.
- If no challenge passes, tell the user the material may not suit a jigsaw, and why.
- Warning signs: "we solved it by logic, not from the experts"; the task feels "unclear".

### 2. Split the material into topics by the challenge
Jigsaw works only with real interdependence: each expert holds knowledge the others lack and the challenge needs.
- Each topic contributes a necessary, irreplaceable component: a mechanism, a piece of evidence, a measurement method, or a constraint.
- Map each topic to concrete locations in the material (sections, pages, figures, specific papers).
- Ensure novelty: if students already know the material, add a new layer per topic (a recent paper, a case, a dataset, a computational result). When everyone already knows it, there are no experts.
- Balance reading load. Contributions need not be equal, but each topic must give a real answer to the guiding questions.
- If the material is a chain (topic B requires topic A), order the teaching along the chain and provide a shared glossary in advance. If the chain is too strong, say the material may not suit a jigsaw.
- Warning signs: "we all already knew the material"; "there were terms I couldn't understand without reading other parts".

### 3. Write cross-topic guiding questions
3–4 questions, each worded identically and relevant to every topic. Templates (adapt to the field):
- What is the mechanism?
- What is the evidence, and how is it measured?
- What happens when the mechanism fails?
- What does this topic let us explain in the challenge, and what does it not explain?
The questions run through all stages: expert prep, teaching and the integration product.
- Warning sign: experts choose what to teach by personal interest ("close to my heart") rather than what the challenge needs.

### 4. Uniform script for the expert stage
Every expert group follows the same four steps:
1. Read the topic and grasp the main ideas.
2. Answer the guiding questions for their topic.
3. Write what their topic **cannot** explain alone.
4. Prepare one expert sheet: one central diagram, answers to the guiding questions, one question for the group.
Define the time freed from reading all the material as a concrete **deepening task** per topic (e.g., analyze the key figure in depth, or read one source outside the material). State the AI policy: the expert sheet is the group's own learning product, not something to hand to a chatbot to produce; say what AI use is allowed (e.g., clarifying concepts, checking understanding).
- Warning sign: freed time goes unused (in the guide's pilot, students rated searching beyond the material 2.1 and dwelling on graphs 2.9).

### 5. Peer teaching in small home groups
Many expert groups presenting in sequence to the whole class feels like a lecture series; learners lose track and individual responsibility diffuses.
- Split each expert group across the home groups, so each home group has one expert per topic and each expert teaches alone.
- Each explanation 6–8 min from the expert sheet, no slides, then 2–3 min questions.
- Facilitator opens with a 2-minute map of the material: how topics connect to each other and to the challenge.
- Each learner fills a personal **connections table** (topic × guiding questions) during teaching; it later feeds the product.
- Warning signs: "I mainly understood my own topic"; "hard to follow explanations in sequence".

### 6. Defined integration product
The product is the skeleton for integration; without structure the group is "lost about the goal". Students build the integration themselves; never hand them a ready-made one.
- Specify the format, e.g.: an answer to the challenge drawing on at least three topics, naming explicitly which topic each claim rests on, plus one synthesis sentence that no single topic would have led to.
- Each expert ensures their topic appears, or explains why it is irrelevant.
- Built in the small home group, not the whole class.
- Warning sign: a topic-by-topic summary (multidisciplinarity) instead of integration.

### 7. Active integration facilitator
Without an involved facilitator, integration stays weak (consistent with research on jigsaw in interdisciplinary settings).
- Write 6–8 circulating prompts tailored to this challenge ("Which topic hasn't appeared yet?", "What does this claim rest on?").
- A 10-minute closing discussion comparing the home groups' products.
- Content expert: available for factual questions. Integration facilitator: holds the central question. One person may hold both roles; say so and keep the roles distinct in the plan.

### 8. Load and timing
A good activity at the end of a long day, or the third of its kind that week, feels like another chore.
- Check how many presentation-based activities parallel courses have that week.
- Don't place the integration stage in the last hours of the day.
- Recommend jigsaw only a few times per course, on material that suits it.

## Default timetable (10 students, 5 topics, 180 min)

| Stage | Min | Grouping | What happens | Product |
|---|---|---|---|---|
| Opening | 10 | Whole class | Challenge, map of the material, guiding questions | — |
| Expertise | 65 | Expert pairs | Script incl. deepening task | Expert sheet |
| Peer teaching | 50 | 2 home groups of 5 | Five 7-min explanations + 2 min questions | Personal connections table |
| Integration | 40 | Home groups | Build product; facilitator circulates | Integration product |
| Comparison & wrap-up | 10 | Whole class | Compare products; phrase the big idea | Shared summary sentence |
| Feedback | 5 | Individual | Short questionnaire | — |

Rescale with the rules under "Defaults" for other class sizes and session lengths; show the recalculated table.

## Deliverables

Produce one package (as a document artifact when the session offers one, otherwise a .docx or markdown file; follow any format the user names), with these sections:
1. **Assumptions and material inventory**: what was provided, what each item contributes, what was left out and why.
2. **Facilitator overview**: challenge, why one topic is not enough, removal-test table, the big idea, model integrative answer with each claim tagged to a topic (facilitator only).
3. **Topic cards** (one per topic): exact locations in the material, the irreplaceable component it contributes, new layer / deepening task, estimated reading load.
4. **Guiding questions** (3–4).
5. **Student handout**: challenge, guiding questions, expert script, expert-sheet template, AI policy.
6. **Connections table** template (topic × guiding questions).
7. **Integration product** format and instructions.
8. **Facilitator prompts** and closing-discussion plan; role split between content expert and integration facilitator.
9. **Timetable** and home-group assignment plan (e.g., experts A1/A2 … E1/E2 → Group 1/Group 2).
10. **Pre-run checklist** (below), each item marked pass / fix.
11. **Assessment**: IKI rubric (below) with challenge-specific descriptors, and the feedback questionnaire.

Offer, in one line, any natural follow-up (e.g., a pre-reading, a computational exercise, or slides for the opening), using other available skills if they fit. Don't build it unasked.

## Pre-run checklist

If any item fails, fix it before running or choose other material.
- The challenge is phrased, authentic, and presented at the opening.
- Removal test passed: removing any topic harms the answer.
- The challenge is not solvable by general reasoning alone.
- Material is new to students, or each topic has a new layer.
- Reading load is balanced across topics.
- 3–4 guiding questions, each relevant to all topics.
- Expert-sheet template and deepening task are ready.
- Home groups planned, one expert per topic in each.
- Integration-product format defined, including the synthesis sentence.
- Facilitator and content expert assigned; facilitator prompts prepared.
- Slot is not in the last hours of the day and does not clash with a similar activity.
- AI-use policy set.

## Assessment: IKI rubric (jigsaw version)

Score each criterion low / medium / high on the integration product.

| Criterion | Original (interdisciplinary) | In the jigsaw: what to look for in the product |
|---|---|---|
| Clarity of purpose | Importance of the theme and need for several fields | Explains why the challenge matters and why one topic is not enough |
| Grounding | Good understanding of domain ideas | Ideas from each topic are presented correctly and precisely |
| Topic contribution to the challenge | Linking domain ideas to the overarching theme | Clear, identifiable contribution of each topic to the answer |
| Synthesis | Combining ideas from different fields into a new insight | A claim resting on two or more topics that follows from none alone |

Write low / medium / high descriptors per criterion, specific to this challenge.

Use both the product and the questionnaire: in the guide's pilot, students' self-perception of integration was lower than the integration actually visible in their writing.

**Feedback questionnaire**: one or two self-report statements per stage (opening, expertise, peer teaching, integration, wrap-up) on a short Likert scale, plus one open question asking for a connection between topics that the student formed.

## Sources the design rests on (cite these; do not add others unverified)

- Kidron, A., & Kali, Y. (2015). Boundary breaking for interdisciplinary learning. *Research in Learning Technology*, 23. (Design principles and components.)
- Kidron, A. (2019). Interdisciplinary learning activities in the education system. Literature review for the Office of the Chief Scientist and the Pedagogical Secretariat, Israel Ministry of Education (in Hebrew). (Core features, dilemmas, teacher roles, rubric.)
- Linn, M. C., Eylon, B., Kidron, A., et al. (2018). Knowledge integration in the digital age. ICLS 2018. (Assessment rubric.)
- Boix Mansilla, V. (2010). Learning to synthesize. *The Oxford Handbook of Interdisciplinarity*.
- Aronson, E. (1978). *The Jigsaw Classroom*. (Classic jigsaw structure.)
- Vestvik, H. T. (2026). Use of the Jigsaw method in interdisciplinary continuing education. *NorSoTL*, 1.
