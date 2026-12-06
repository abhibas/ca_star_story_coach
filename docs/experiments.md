# Prompt experiments
Rules: one change at a time, against the same starting prompt (v1, version 9a32ea85); tuning cases only; 3 runs per case.
Scorer for tuning runs: the engineer (an AI assistant). Advisory, not a human or partner score. The held-out half is scored by a human partner.

| # | One change | Right target | No invented facts | One question | Respects control | All four | Action rated solid when two actions given | Calls for 27 runs | Decision |
|---|---|---|---|---|---|---|---|---|---|
| Start | none (v1) | 22/27 | 24/27 | 26/27 | 27/27 | 18/27 (67%) | 1/12 | 31 | starting point |
| A | action rule: count each different thing; two means solid (version 62726f1e) | 24/27 | 23/27 | 27/27 | 27/27 | 20/27 (74%) | 8/12 | 28 | owner to decide |

## What A showed
- The targeted rating improved a lot (1/12 to 8/12). Case 2 (library sale) stayed "thin" 3 of 3.
- Side effect: case 16, with one action, was rated solid in 1 of 3.
- The overall change (18 to 20 of 27) is small enough to be run-to-run noise.
- New failures seen in both: case 3 asks "after you took those steps" when no steps were given; case 2 keeps asking although the user gave a result.

## Candidates next
- B: a question must not assume steps or outcomes the user has not stated (case 3).
- C: say that a before/after statement with no number makes the result solid (case 2).
