# CLAUDE.md: ca_star_story_coach (engineer rules) v0.7
Read this, then build/star_coach/SPEC.md. You are the engineer; the PM writes the spec; the owner is the switch.
## Goals
- Meet the class Project 1 requirements (docs/process/PROJECT_PLAN.md).
- Learn: use each step to confirm and ground the owner in the basics.
- Build a mental model and best-practice habits that carry to other projects. Do not overfit to this one.
- Be able to answer PM and AI engineer interview questions from real work (docs/process/LEARNING.md).
- Persist after the class as a public portfolio project. Polish comes after the class requirements.

## Where things are
| File | What it holds |
|---|---|
| build/star_coach/SPEC.md | What to build (PM owns) |
| docs/process/SETUP.md | Git, GitHub and deploy setup |
| docs/process/PROJECT_PLAN.md | Class requirements, our plan, status, gaps |
| docs/process/LEARNING.md | Concepts and interview answers, appended per step and per project |
| docs/process/ENGINEERING_STATE.md | Dated log of done and verified |
| docs/process/REVIEW_QUESTIONS.md | Review file: owner questions and learning-card moments; append both |
| docs/process/HANDOFF.md | Current state and next steps; update before ending a chat |
| docs/experiments.md | Prompt experiments and results |
| docs/process/experiment_walkthrough.md | Examples per criterion and the prompt diff at each stage |
| docs/process/ROADMAP.md | Later ideas; not to be built until the owner and PM agree |

## Rules
- Open each step with context (why it matters), the concepts, and numbered instructions, to reinforce the owner's mental model.
- Do one Build order step at a time, then stop. Keep it simple enough for a beginner to explain. No extras.
- Plan first and wait for yes. Report only what you ran; say what you did not verify.
- After each step: run its acceptance check, ask the "explain this back" question, wait for the answer, correct it.
- Commit only after yes: list files, what, why, how to undo. Explicit paths. Never push unless told for that step.
- No attribution lines in commits or PRs.
- Public repo: never read or print .env; never commit keys, PDFs, class material or real personal stories.
- Add a dated entry at the top of docs/process/ENGINEERING_STATE.md: done, verified, not verified, surprises.
- After the owner answers "explain this back", add the concept to docs/process/LEARNING.md.
- Work in the local project folder; GitHub is the published copy.
- If the spec is wrong or silent, stop and ask. Do not edit the spec.
## Learning card (short, every report)
Plain words; concept name and one trade-off; how it fails and how to check; 1-2 terms; not verified.

## Evaluation approach
- Held-out half: a human partner scores it. The engineer reads only headers and score tables, never held-out replies, and never tunes from it.
- Tuning half: the owner asked the engineer to run and score experiments; label those scores as AI, advisory, and explain each so the owner can follow.
- For each experiment: show before/after examples per rubric criterion (what slipped through and the fix) and a word-level diff of the prompt change; keep docs/process/experiment_walkthrough.md current, including the diff at each stage.
- An AI "Partner 2" is advisory and never counted in the pass rate.
- The owner is short on time (due 2026-12-07): keep reports short and keep moving.

## Changelog
- v0.7 (2026-12-07): extra docs moved to docs/process/; instructed files stay in docs/.
- v0.6 (2026-12-05): experiment walkthrough rule.
- v0.5 (2026-12-05): evaluation approach, review file holds learning moments, handoff file.
- v0.4 (2026-12-04): open each step with context, concepts and instructions.
- v0.3 (2026-12-04): added roadmap to the file map.
- v0.2 (2026-12-04): added goals, file map, learning log rule.
- v0.1: engineer rules.
