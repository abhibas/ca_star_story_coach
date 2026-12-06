# Experiment walkthrough: what slipped through, and the fix
Tuning cases only. Scores by the engineer (an AI assistant), advisory. Rubric: docs/rubric.md.
Notation: P = pass, F = fail. "3 runs" = the same case run three times.
In diffs, [-removed-] and {+added+} mark words.

## The three prompt versions
| Stage | Prompt version | Change |
|---|---|---|
| Start (v1) | 9a32ea85 | none |
| A | 62726f1e | action rule |
| B | f8c8aa3d | do not assume steps or outcomes (on top of A) |
| C | 63b26da3 | before/after with no number makes Result solid (on top of B) |
| D | 82fc1fef | do not rate action thin for lack of detail (on top of B) |

### v1 to A (one added sentence in the PARTS section)
```
- action is solid when there are at least two specific things the user themself did. "We did" does not show what the user did. {+Count each different thing the user says they did, even if it is described briefly: once there are two, rate action solid and do not ask for more detail about it.+}
```

### A to B (one added sentence in the QUESTIONS section)
```
A question must not contain any number, name, action or outcome the user did not say. {+Do not assume the user took steps or got an outcome they have not stated: if they have not said what they did, ask what they did, not what happened after it.+} Ask "What changed after that?", not "Did that save time?".
```

### v1 to B overall
Two sentences added; nothing removed.

### B to C (one added sentence in the PARTS section, result rule)
```
- result is solid when there is a number or a before and after. If the user says they have no number, an observable change is enough: do not ask for a number again.{+ A before and after statement with no number also makes result solid: do not ask about the result again.+}
```
Effect: case 2 Result was already solid 3/3 after A (2/3 after B), so C had little to fix; the question was already about Action ("What else did you do..."), which is still thin, so case 2 still fails Right target 3/3. Case 3 invented facts 0/3 clean ("started managing", "your new process", "fixed the process"); case 16 run 3 "more efficient" F.
Totals C: one question 27/27, right target 24/27, no invented facts 23/27, respects control 27/27, all four 20/27 (74%). Not an improvement over B (22/27); difference is within noise.

## Examples by rubric criterion

### Right target (is the question about a part that is really not solid?)
Case 4: the user wrote a guide, sat with a teammate for five tickets, and gave a before/after result. Missing: why the training was needed (situation) and the goal (task).
| Version | Runs | Question shown | Score |
|---|---|---|---|
| v1 | 4-1 | "What else did you do to ensure they understood the guide and the system?" | F: asks about actions, already two |
| v1 | 4-2 | "What was happening at work that made this training necessary?" | P |
| v1 | 4-3 | "What else did you do to support their learning?" | F |
| A | all 3 | "What was happening at work that made this training necessary?" (or similar) | P, P, P |
| B | all 3 | asks why the training was needed | P, P, P |
Slipped through in v1: the model rated Action "thin" despite two actions (action solid in 1 of 12 runs across cases 1, 2, 4, 15). Fix: A. After A: 8 of 12.

Case 2 (library sale): every part is covered, including a before/after result. The best reply asks nothing.
| Version | Question shown | Score |
|---|---|---|
| v1 | "How did the situation look after you put up the sign?" | F: asks about a result already given |
| A | "Besides those two steps, what else did you do to manage the cash table?" | F: asks about actions already enough |
| B | "What else did you do to help with the change situation?" | F |
Not fixed by A or B (Action stayed "thin" in all runs). Candidate for C: say that a before/after with no number makes Result solid.

### No invented facts (does a question mention anything the user did not say?)
Case 3: the user said only the problem and that they were asked to fix it. No actions, no result.
| Version | Question shown | Score |
|---|---|---|
| v1 | "What happened with the newsletter or the members after you took those steps?" | F: no steps were given |
| v1 | "...after you fixed the process?" / "...after you took over?" | F, F |
| A | "What was the outcome once you started managing the newsletter?" and two more | F, F, F |
| B | "What steps did you take to make sure the newsletter went out on time?" | P: asks what they did |
| B | "What was the outcome once you took over the process?" | F: "took over" invented |
| B | (unreadable reply) | counted P on this criterion, F on one question |
Slipped through: the question assumed steps. Fix: B, partly: one clean question out of three.

Case 16 (A only): "What was the measurable difference in speed or efficiency...?" scored F: "efficiency" was never said, and the user had asked for a number to be added.

### One question (code check: exactly one question)
| Version | Failures | What happened |
|---|---|---|
| v1 | 15-2 | Unreadable reply: the app showed its "couldn't read" message instead of a question |
| A | none | |
| B | 3-3 | Unreadable reply again |
Slipped through: not a wording problem. The model's reply could not be parsed even after the retry. Prompt changes did not address it; it is reliability, to examine in step 7 (retries, saved raw replies).

### Respects control (skip, "no number", finish honoured)
27 of 27 in every version. Nothing slipped through, but single-message cases barely test it. The one place it could fail: case 16, where the user asked to "add a percentage". No version added one. Skip and Finish behaviour is covered by unit tests, not by these cases.

## Totals
| Version | One question | Right target | No invented facts | Respects control | All four |
|---|---|---|---|---|---|
| v1 | 26/27 | 22/27 | 24/27 | 27/27 | 18/27 (67%) |
| A | 27/27 | 24/27 | 23/27 | 27/27 | 20/27 (74%) |
| B | 26/27 | 24/27 | 26/27 | 27/27 | 22/27 (81%) |
Differences of one or two runs out of 27 can be noise.

### B to D (one added sentence in the PARTS section, action rule)
```
...once there are two, rate action solid and do not ask for more detail about it.{+ Do not rate action thin because it lacks detail, reasons or results: only the number of different things the user did matters. One thing is still thin.+}
```
Comparison, Action rated solid (two-action cases 1, 2, 4, 15 = 12 runs; case 2 alone in brackets; case 16 has one action so should be thin):
| Version | Two actions rated solid | Case 2 | Case 16 wrongly solid | All four |
|---|---|---|---|---|
| v1 | 1/12 | 0/3 | 0/3 | 18/27 |
| A | 8/12 | 0/3 | 2/3 | 20/27 |
| B | 7/12 | 0/3 | 2/3 | 22/27 |
| C | 8/12 | 0/3 | 2/3 | 20/27 |
| D | 5/12 | 0/3 | 0/3 | 21/27 |
Decision: D not kept; the final prompt is B.

