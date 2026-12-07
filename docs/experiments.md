# Prompt experiments
Rules: one change at a time; A started from v1 (version 9a32ea85); B is applied on top of the kept A and compared with A; tuning cases only; 3 runs per case.
Scorer for tuning runs: the engineer (an AI assistant). Advisory, not a human or partner score. The held-out half is scored by a human partner.

| # | One change | Right target | No invented facts | One question | Respects control | All four | Action rated solid when two actions given | Calls for 27 runs | Decision |
|---|---|---|---|---|---|---|---|---|---|
| Start | none (v1) | 22/27 | 24/27 | 26/27 | 27/27 | 18/27 (67%) | 1/12 | 31 | starting point |
| A | action rule: count each different thing; two means solid (version 62726f1e) | 24/27 | 23/27 | 27/27 | 27/27 | 20/27 (74%) | 8/12 | 28 | owner to decide |
| B | on top of A: do not assume steps or outcomes the user has not stated; if they gave no actions, ask what they did (version f8c8aa3d) | 24/27 | 26/27 | 26/27 | 27/27 | 22/27 (81%) | 7/12 | 29 | owner to decide |
| C | on top of B: a before and after with no number makes result solid, do not ask about it again (version 63b26da3) | 24/27 | 23/27 | 27/27 | 27/27 | 20/27 (74%) | n/a | 27 | not kept: no gain; final prompt stays B (owner, 2026-12-06) |
| D | on top of B: do not rate action thin for lack of detail; only the count of different things matters; one is still thin (version 82fc1fef) | 24/27 | 24/27 | 27/27 | 27/27 | 21/27 (78%) | 5/12 | 27 | not kept; final prompt stays B |

## What A showed
- The targeted rating improved a lot (1/12 to 8/12). Case 2 (library sale) stayed "thin" 3 of 3.
- Side effect: case 16, with one action, was rated solid in 1 of 3.
- The overall change (18 to 20 of 27) is small enough to be run-to-run noise.
- New failures seen in both: case 3 asks "after you took those steps" when no steps were given; case 2 keeps asking although the user gave a result.

## What B showed
- Compared with A, "no invented facts" went from 23/27 to 26/27. Case 3 (no actions given): one clean question about what the user did, one still assumed "took over", one unreadable reply.
- Overall 20 to 22 of 27, again small. Still failing: case 2 keeps asking although every part is already covered; case 16 rated solid on a single action in 2 of 3 runs.
- One unreadable reply (case 3 run 3), found as before.

## What C showed
- C's target was already mostly cleared before C. Case 2 Result was solid 0/3 in v1, 3/3 in A (a side effect of A), 2/3 in B, 3/3 in C. The question after A was already about Action, because Action stayed "thin" in every version. So C added almost nothing to case 2; the real blocker is the Action rating.
- Lesson: after each change, recheck whether the next candidate failure still exists before spending a run on it. Reading B's case 2 ratings would have shown this without running C. The run still counts as a one-change experiment with a negative result.
- Overall 22 to 20 of 27: no gain. The drop is case 3 (three invented-fact failures: "started managing", "your new process", "fixed the process") and case 16 run 3 ("efficient"). B's case 3 had one clean run, so this is likely noise; C did not touch case 3.
- No unreadable replies in C (27 calls for 27 runs).

## What D showed (aimed at case 2 Action, the biggest remaining failure after B)
- Action rated solid when two actions were given (cases 1, 2, 4, 15; 12 runs): v1 1, A 8, B 7, C 8, D 5. D made it worse.
- Case 2 stayed thin in 3 of 3 under all five versions, so the wording did not move it. Case 1 fell from 3/3 to 1/3.
- One-action case 16 (should be thin): solid in 0 of 3 under D (A 2, B 2, C 2). D did get that right.
- Overall 21/27 vs B 22/27: no gain. The remaining failures are case 2 Right target (Action thin) and case 3 invented facts, the same as before.
- Reading: this model's Action rating is noisy and prompt wording alone did not fix it. Options for later: a code-side check, a bigger model, or showing the model an example (risks overfitting). Logged as a known limit.

## Candidates next
- Case 2 is blocked by the Action rating, not the Result rule. Possible D: when all four parts are otherwise solid-looking, a shorter action example. Not run.

## Step 7 before and after (same prompt B, version f8c8aa3d)
Changes: retries and timeout (7b), history trimming with history_turns 5 (7c), tokens-only usage summary (7d). Simulated failures use evals/fake_provider.py, not the real vendor.

### Quality check (tuning half, 3 runs, engineer-scored, advisory)
| | One question | Right target | No invented facts | Respects control | All four |
|---|---|---|---|---|---|
| B before step 7 | 26/27 | 24/27 | 26/27 | 27/27 | 22/27 (81%) |
| B after step 7 | 27/27 | 24/27 | 24/27 | 27/27 | 21/27 (78%) |
Same failures as before (case 2 asks about a part already given; case 3 assumes steps). Difference is within noise. All cases are single messages, so trimming (which starts at message 6) was not exercised here; this checks retries and the new code path only.

### Tokens for the fixed 10-message script plus Finish (real model, one run each)
| | Input | Output | Calls | Input per call |
|---|---|---|---|---|
| Before (no trimming) | 9011 | 1407 | 11 | 750 rising to 986 |
| After (history_turns 5) | 8861 | 1213 | 11 | levels off near 905 from message 6 |
Saving is about 2% on 10 short messages; the fixed system prompt dominates. Output varies run to run, so compare input only. The earlier baseline ten_turns (13524 tokens, 15 calls) used prompt v1 with unreadable replies and is not comparable.

### API failures (one send each, fake provider)
| Mode | Before: requests, what the user saw | After: requests, what the user sees |
|---|---|---|
| fails once (503) | 1, error | 2, normal question |
| always 503 | 1, "run setup_check" | 3, "service having trouble", text kept |
| 429 | 1, busy message | 3, busy message |
| 401 | 1, error | 1, error (not retried) |
| empty reply | 1, error | 1, error (not retried) |
| hang | waits past 15 s, no end | gives up after 93 s, "took too long" |
| unreachable | 0, "couldn't reach" | 0, same, after 3 s of retries |
Trade-off: a real outage now takes up to about 93 s to report. Not tested against the real vendor.

### Trimming check: does history_turns change behaviour? (messages 6-10, 3 runs each, real model)
File: evals/results/2026-12-07_1405_step7_trim_trim_check.md. Scores by the engineer (AI, advisory); the ten-message script is invented.
| | Trimming on (5) | Trimming off |
|---|---|---|
| Input tokens per call, messages 6-10 (average) | 899 | 927 |
| Input tokens at message 10 (average) | 909 | 969 |
| Same targeted part, run vs run (out of 15, same mode) | 11 | 12 |
| Same targeted part, on vs off (out of 15) | 13 | |
| Same ratings, same mode (out of 15) | 5 | 7 |
| Same ratings, on vs off (out of 15) | 6 | |
| Rubric on questions asked (Right target pass, of 15 turns) | 12 | 13 |
| Invented facts / respects control (fails) | 0 | 0 |
Reading: the on-vs-off agreement (13/15 target, 6/15 ratings) is about the same as the run-to-run agreement within one mode (11-12/15 and 5-7/15). So trimming did not change behaviour beyond the model's own variation. The failures are the same kind in both modes: after the user gave a before/after at message 9, or "I do not have a number" at message 10, the coach sometimes still asked about the result (3 of 15 turns with trimming, 2 of 15 without; one off-mode run asked about the task, already solid). Trimming saved about 3% of input tokens over messages 6-10 and about 6% at message 10, growing with length.
Also a finding: part ratings differ between runs of the same setup (same ratings only 5-7 times of 15). Ratings are noisy regardless of trimming; this supports showing them as "coach's estimate" and, later, moving the Action count into code.
Limit: one script, 3 runs, a 2-3 turn difference is noise.

