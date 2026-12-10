# STAR Story Coach: write-up
Live: https://dmzrkhc9obsbcchuw4hiq4.streamlit.app/ | Repo: https://github.com/abhibas/ca_star_story_coach

Built from a written spec ([build/star_coach/SPEC.md](build/star_coach/SPEC.md)) with a step-by-step build order and an acceptance check per step. How the work was organised, the agent team and how AI work was evaluated: see [APPROACH.md](APPROACH.md).

## Purpose
Help someone turn their own experience into one STAR story (Situation, Task, Action, Result), one question at a time, without ever inventing facts. Personality brief: a warm coach, like a friendly interviewer; one job: find the weakest part and ask one open question; warm and brief, never suggests facts.
Design: the model rates the four parts and proposes a question; plain code numbers the sentences, merges tags, picks the next question and builds the draft from the user's own words.

## How I measured it
Rubric of four pass/fail criteria (one question, right target, no invented facts, respects control), 18 invented cases split 9 tuning and 9 held out, a baseline before any change, then four one-change prompt experiments, 3 runs per case. Tuning runs were scored by an AI interim scorer (advisory); the held-out half is reserved for a human partner and the engineer never read it.

## Scores (tuning half, 27 runs each, all four criteria passed)
| Version | Change | All four |
|---|---|---|
| v1 | baseline | 18/27 (67%) |
| A | count each different action; two means solid | 20/27 (74%) |
| B | do not assume steps or outcomes (kept; final prompt) | 22/27 (81%) |
| C | before/after with no number makes Result solid | 20/27 (not kept) |
| D | do not rate Action thin for lack of detail | 21/27 (not kept) |
After the step 7 changes, B rescored 21/27 (78%), within noise. The held-out half has the code check only so far: one question passes 24/27 on v1 and 26/27 on B. Human partner scores are pending.
Experiment A moved the targeted rating from 1 of 12 to 8 of 12; the rest are small differences of one or two runs, which can be noise.

## Before and after (the three numbers)
| Measure | Before (baseline: prompt v1, before step 7) | After (prompt B, step 7 changes) |
|---|---|---|
| Quality: rubric pass rate, held-out half | pending human scores; code check "one question" 24/27 | pending human scores; code check "one question" 26/27 |
| Cost: tokens, fixed 10-message conversation plus Finish | 13,524 (15 calls, one unreadable reply) | 10,074 (11 calls); trimming alone took 10,418 to 10,074 |
| Robustness: does the app still answer when the API fails | friendly message, text kept, no retry, a hanging call never ends | fails-once recovers with a normal reply; 503 and 429 give a friendly message after 3 attempts; a wrong key is not retried; a hang gives up after about 93 s |
Notes: the prompt change (v1 to B) and the step 7 changes both contribute to the cost drop, so the trimming effect is shown separately; it saved about 2% on 10 short messages and about 6% at message 10, and did not change behaviour beyond run-to-run variation (docs/experiments.md). Robustness was tested with a fake provider, not the real vendor. The held-out rubric pass rate needs human scoring of `evals/results/finalB_scoresheet.html`; it will be added when scored.

## What failed
- Case 2 (library sale): Action stayed "thin" in 3 of 3 runs under all five prompt versions, so the coach asks for more actions it does not need. Wording changes did not fix it, and D lowered a different case.
- Case 3: with no actions given, questions sometimes assume steps the user never said.
- Ratings vary run to run: the same input gets the same ratings only about 40% of the time on later messages, so they are shown as "coach's estimate".
- About 1 in 14 baseline replies were unreadable JSON; this dropped to none in the later runs (27 calls for 27 runs).

## Limits
Small sample (27 runs, noise of 1-2), invented cases written with AI help, an AI interim scorer (advisory) for tuning runs, one model, simulated failures. Human partner scores of the held-out half are pending; the scoring sheet is ready.

## Next
1. Human partner scores of the held-out sheet; compare; revise the most-disputed criterion.
2. Action rating: count actions in code, or test an invented example in the prompt, as one-change experiments.
3. Add real (anonymised, consented) user failures to the test set, refresh the held-out half, and rerun on every prompt, model or settings change.
4. Test failures against the real provider, and add prices to the token log.
