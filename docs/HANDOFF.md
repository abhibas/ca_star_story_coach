# Handoff for a fresh chat (updated 2026-12-05)
Read CLAUDE.md, build/star_coach/SPEC.md, this file, then the top of docs/ENGINEERING_STATE.md. Due Mon 2026-12-07.

## Where we are
- Steps 0-5 committed and pushed. App live: https://dmzrkhc9obsbcchuw4hiq4.streamlit.app/
- Step 6 in progress, NOT committed: evals/run_evals.py, baseline result files, tuning runs, docs/experiments.md, docs/REVIEW_QUESTIONS.md, and prompts/star_coach_prompt.txt holding experiment A (not live until pushed).
- Held-out baseline replies are saved (prompt v1). A human partner scores them. Do not open those files beyond header and score table.
- Leave out of commits: evals/results/*_scored_test.md and baseline_scoresheet.html.

## Next, in order
1. Owner decides whether to keep experiment A. 
2. Experiments B and C (each is v1 plus one change; docs/experiments.md).
3. Before step 7: record a "fails once" API failure as a before number (runner needs a small addition).
4. Commit step 6 (baseline replies committed before step 7), push best prompt.
5. Held-out run with the best prompt for the partner.
6. docs/saved_replies.md: 5 replies, scored by partners; rewrite the most-disputed criterion.
7. Step 7: history_turns, retries, usage and cost log; rerun ten_turns and api_failure.
8. Step 8: README (AI-help line), docs/writeup.md; owner posts to Discord.

## Open for the PM
docs/PROJECT_PLAN.md open notes; also partner score may arrive after step 7 starts (replies are frozen and committed first); engineer-scored tuning runs versus "model-as-judge: out".
