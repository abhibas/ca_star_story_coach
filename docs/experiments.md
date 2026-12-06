# Prompt experiments
Rules: one change at a time; A started from v1 (version 9a32ea85); B is applied on top of the kept A and compared with A; tuning cases only; 3 runs per case.
Scorer for tuning runs: the engineer (an AI assistant). Advisory, not a human or partner score. The held-out half is scored by a human partner.

| # | One change | Right target | No invented facts | One question | Respects control | All four | Action rated solid when two actions given | Calls for 27 runs | Decision |
|---|---|---|---|---|---|---|---|---|---|
| Start | none (v1) | 22/27 | 24/27 | 26/27 | 27/27 | 18/27 (67%) | 1/12 | 31 | starting point |
| A | action rule: count each different thing; two means solid (version 62726f1e) | 24/27 | 23/27 | 27/27 | 27/27 | 20/27 (74%) | 8/12 | 28 | owner to decide |
| B | on top of A: do not assume steps or outcomes the user has not stated; if they gave no actions, ask what they did (version f8c8aa3d) | 24/27 | 26/27 | 26/27 | 27/27 | 22/27 (81%) | 7/12 | 29 | owner to decide |

## What A showed
- The targeted rating improved a lot (1/12 to 8/12). Case 2 (library sale) stayed "thin" 3 of 3.
- Side effect: case 16, with one action, was rated solid in 1 of 3.
- The overall change (18 to 20 of 27) is small enough to be run-to-run noise.
- New failures seen in both: case 3 asks "after you took those steps" when no steps were given; case 2 keeps asking although the user gave a result.

## What B showed
- Compared with A, "no invented facts" went from 23/27 to 26/27. Case 3 (no actions given): one clean question about what the user did, one still assumed "took over", one unreadable reply.
- Overall 20 to 22 of 27, again small. Still failing: case 2 keeps asking although every part is already covered; case 16 rated solid on a single action in 2 of 3 runs.
- One unreadable reply (case 3 run 3), found as before.

## Candidates next
- C: say that a before/after statement with no number makes the result solid (case 2).
