# Handoff for a fresh chat (updated 2026-12-05)
Read CLAUDE.md, build/star_coach/SPEC.md, this file, docs/process/experiment_walkthrough.md, and the top of docs/process/ENGINEERING_STATE.md. Due Mon 2026-12-07.

## First thing in the new chat
The owner asked to start with a walkthrough of experiments A and B: for each rubric criterion, the before and after scores on real examples (docs/process/experiment_walkthrough.md), the one-sentence prompt diff for each, and a visual of the API failure idea. Re-explain these, check the owner understands, then run experiment C.

## Where we are
- Steps 0-5 committed and pushed. App live: https://dmzrkhc9obsbcchuw4hiq4.streamlit.app/
- Step 6 in progress. Everything through experiment B and the walkthrough is committed and pushed (owner approved on 2026-12-05). The live app now runs the prompt with A plus B once Streamlit redeploys; the held-out baseline was measured on v1.
- Tuning scores (all four criteria passed, engineer-scored, advisory): v1 18/27, A 20/27, B 22/27.
- Held-out baseline replies are saved (prompt v1). A human partner scores them. Do not open those files beyond header and score table. The owner is passing evals/results/baseline_scoresheet.html to a partner.
- Leave out of commits: evals/results/*_scored_test.md and baseline_scoresheet.html.

## Update 2026-12-06
Experiment C run and not kept; final prompt is B (f8c8aa3d). Held-out run on B saved as evals/results/*finalB_held_out.md (not opened); partner sheet evals/results/finalB_scoresheet.html. Printable prompt and interview sheet: evals/results/prompt_b_and_interview_sheet.html. Experiment D (Action count) run and not kept; final prompt stays B, so the finalB held-out sheet is valid. Case 2 Action thin is a logged known limit. Step 7 API test: use a unit-test fake that fails once, not a local server.

## Next, in order
1. Walkthrough of A and B (above). B is already committed and pushed.
2. Experiment C: tell the model a before/after statement with no number makes Result solid (case 2). Run on the tuning half (3 runs), score, add to docs/experiments.md and the walkthrough.
3. Owner chooses the final prompt. Run the held-out half with it for the partner; commit; push on the owner's yes (this updates the live app).
4. Before step 7: add a "fails once" API failure to the runner and record its before result (the current test uses a provider that never answers).
5. docs/saved_replies.md: 5 replies scored by partners; rewrite the most-disputed criterion.
6. Step 7: history_turns, retries, usage and cost log; rerun ten_turns and both API failure tests.
7. Step 8: README (AI-help line), writeup.md; owner posts to Discord.

## Open for the PM
docs/process/PROJECT_PLAN.md open notes; partner score may arrive after step 7 starts (replies are frozen and committed first); engineer-scored tuning runs versus "model-as-judge: out"; unreadable replies (about 1 in 14 calls) found by the baseline.
