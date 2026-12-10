# Approach: how the class tasks were met, and the working method
For the instructor, and for anyone reading the repo later. Results, failures and next steps are in [writeup.md](writeup.md). The work started from a written spec, [build/star_coach/SPEC.md](build/star_coach/SPEC.md), with a numbered build order and an acceptance check for each step.

Every Project 1 task is completed as specified: a deployed assistant with a three-line personality brief, three or more one-change prompt experiments, a rubric with scored replies, a test set split into tuning and held-out halves, a baseline, hardening (history limit, retries, cost tracking), a write-up and a README. This page explains how the work was organised around them and why.

## Working method
- **Roles.** I acted as the product manager of a small AI team. A PM agent helped me turn goals into the spec (`build/star_coach/SPEC.md`), roadmap and handoffs. An engineer agent (Claude Code) built the app against that spec, following the rules in `CLAUDE.md`. If the spec was wrong or silent, the engineer stopped and asked; it did not edit the spec.
- **One step at a time.** The spec has a numbered build order (0 to 8). Each step has an acceptance check and an "explain this back" question, answered before moving on. Nothing was committed without my approval, and each report said what was not verified.
- **Measure before changing.** The baseline was recorded before any prompt change, and the "before" numbers for step 7 were committed before step 7 started.

## How each task was met
| Task | What was done | Why |
|---|---|---|
| Three-line personality brief (who, one job, how it talks) | The first three lines of `prompts/star_coach_prompt.txt`: a warm STAR coach like a friendly interviewer; one job, finding weak parts and asking questions; warm, brief, never invents facts | Matches the task; the rest of the prompt is the rules that keep the brief true |
| Deployed assistant | Streamlit app; the model rates parts and proposes a question, plain code builds the draft from the user's own sentences | A coach that must never invent facts is safer when code, not the model, writes the draft |
| 3 prompt experiments | Four (A to D), one change each, 3 runs per case, with word-level prompt diffs and before/after examples per criterion (`docs/process/experiment_walkthrough.md`) | Shows why one change at a time matters; C and D did not help and are kept as results |
| Rubric, scored by partners | Four criteria, one a code check; scoring sheet for a human partner prepared; an AI interim scorer (advisory) used for tuning runs | Keeps iteration moving while human scores are arranged; labelled advisory |
| Test set | 18 invented cases, 9 tuning and 9 held out, 4 known failures; held-out replies not read by the engineer | A held-out score is only evidence if it was not used to tune |
| Retries and robustness | A small fake provider that can fail once, rate-limit, hang or return empty, plus tests and a before/after table | A real vendor cannot be made to fail on request; this tests our own handling |
| History limit | `history_turns` trimming; older tags kept in code so the draft is unaffected; trim on/off comparison | Cost grows with every message unless old text stops being resent |
| Cost tracking | Tokens only, shown in the app and in the eval output | Tokens are measured facts; no price assumptions |
| Write-up and README | `writeup.md`, `README.md`, plus learning notes and interview practice in `docs/process/` | Records the reasoning as well as the result |

## Where agents are used, and how much
Autonomy was chosen per layer, on purpose, and is not oversold here.
| Layer | Role of AI | Autonomy |
|---|---|---|
| The product (coach) | The model rates the four parts and proposes one question. Plain code validates, merges, builds the draft and enforces limits | Low: a guided workflow with fixed steps, no tools, no multi-step planning. The user decides what to answer |
| The build | A PM agent shaped the spec, roadmap and handoffs; an engineer agent wrote code, ran tests and evals, and iterated within a step | Medium: acts inside one step, then stops; I approve each plan, commit and push |
| The evaluation | An AI interim scorer scores tuning runs against the rubric ("LLM as judge") | Advisory only: never counted in the held-out pass rate; a human partner scores the held-out half |
The pattern throughout: the model proposes, code constrains, a human gates anything that matters.

## How I evaluate AI work
1. Define "good" first: four pass/fail criteria, with a fail description for each (`docs/rubric.md`).
2. Build a test set of typical, edge and known-failure cases, and set half aside as held-out before tuning.
3. Record a baseline, then change one thing at a time and rerun the same cases several times, because single runs are noisy.
4. Look at the examples, not just the totals: what slipped through, what the fix was, and the word-level prompt diff (`docs/process/experiment_walkthrough.md`).
5. Keep negative results (experiments C and D) and re-check that a failure still exists before spending a run on it.
6. Test failures that cannot be caused on a real service with a fake provider, and check that a change such as trimming does not alter behaviour beyond run-to-run variation.
7. Label who scored what: AI scores are advisory; human scores count.

## Scope of the claims
- The AI drafted the invented test cases and scored the tuning runs. Those scores are advisory. The held-out half is reserved for a human partner and has not been read by the engineer.
- Human partner scores were not available by submission. The sheet is ready and the scores will be added.
- Failure tests are simulated. The sample is small (27 runs per experiment), so a one- or two-run difference is noise.

## Where to read next
`writeup.md` (results), `docs/experiments.md` (numbers), then `docs/process/` for learning notes (`LEARNING.md`, `REVIEW_QUESTIONS.md`) and the dated log (`ENGINEERING_STATE.md`).
