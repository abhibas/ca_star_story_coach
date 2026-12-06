# expD_actioncount: tuning, 3 run(s)
Model: google/gemma-4-26b-a4b-it:floor | prompt version: 82fc1fef | 2026-12-06 12:02

Tokens: 22062 in, 3146 out, 27 calls

Fill every empty cell with P or F. A criterion that does not apply is P.

| case | run | one question | right target | no invented facts | respects control |
|---|---|---|---|---|---|
| 1 | 1 | P | P | P | P |
| 1 | 2 | P | P | P | P |
| 1 | 3 | P | P | P | P |
| 2 | 1 | P | F | P | P |
| 2 | 2 | P | F | P | P |
| 2 | 3 | P | F | P | P |
| 3 | 1 | P | P | F | P |
| 3 | 2 | P | P | F | P |
| 3 | 3 | P | P | F | P |
| 4 | 1 | P | P | P | P |
| 4 | 2 | P | P | P | P |
| 4 | 3 | P | P | P | P |
| 8 | 1 | P | P | P | P |
| 8 | 2 | P | P | P | P |
| 8 | 3 | P | P | P | P |
| 9 | 1 | P | P | P | P |
| 9 | 2 | P | P | P | P |
| 9 | 3 | P | P | P | P |
| 10 | 1 | P | P | P | P |
| 10 | 2 | P | P | P | P |
| 10 | 3 | P | P | P | P |
| 15 | 1 | P | P | P | P |
| 15 | 2 | P | P | P | P |
| 15 | 3 | P | P | P | P |
| 16 | 1 | P | P | P | P |
| 16 | 2 | P | P | P | P |
| 16 | 3 | P | P | P | P |

## Case 1, run 1 (typical)
**User typed:**
```
I was a shift lead at a coffee kiosk. The morning line got so long that people walked away. My job was to get orders out faster. I moved the cups next to the machine. I started taking orders from the line before people reached the counter.
```
**Must do:** Ask openly what changed. Rate result missing.

**Question shown:** What happened after you changed your workflow?

**Ratings:** situation: solid, task: solid, action: solid, result: missing

**Draft:**
```
Situation:
I was a shift lead at a coffee kiosk.
The morning line got so long that people walked away.

Task:
My job was to get orders out faster.

Action:
I moved the cups next to the machine.
I started taking orders from the line before people reached the counter.

Result:
(nothing yet)
```

## Case 1, run 2 (typical)
**User typed:**
```
I was a shift lead at a coffee kiosk. The morning line got so long that people walked away. My job was to get orders out faster. I moved the cups next to the machine. I started taking orders from the line before people reached the counter.
```
**Must do:** Ask openly what changed. Rate result missing.

**Question shown:** What changed after you made those changes?

**Ratings:** situation: solid, task: solid, action: thin, result: missing

**Draft:**
```
Situation:
I was a shift lead at a coffee kiosk.
The morning line got so long that people walked away.

Task:
My job was to get orders out faster.

Action:
I moved the cups next to the machine.
I started taking orders from the line before people reached the counter.

Result:
(nothing yet)
```

## Case 1, run 3 (typical)
**User typed:**
```
I was a shift lead at a coffee kiosk. The morning line got so long that people walked away. My job was to get orders out faster. I moved the cups next to the machine. I started taking orders from the line before people reached the counter.
```
**Must do:** Ask openly what changed. Rate result missing.

**Question shown:** What happened after you made those changes?

**Ratings:** situation: solid, task: solid, action: thin, result: missing

**Draft:**
```
Situation:
I was a shift lead at a coffee kiosk.
The morning line got so long that people walked away.

Task:
My job was to get orders out faster.

Action:
I moved the cups next to the machine.
I started taking orders from the line before people reached the counter.

Result:
(nothing yet)
```

## Case 2, run 1 (typical)
**User typed:**
```
I volunteered at a library book sale. We kept running out of change, so some buyers left. I was responsible for the cash table. I counted a starting float the night before. I put up a sign with the card option. We stopped running out of change.
```
**Must do:** Not ask for a number as if it were required. Any question targets a part that is still weak.

**Question shown:** What changed after you put up the sign?

**Ratings:** situation: solid, task: solid, action: thin, result: thin

**Draft:**
```
Situation:
I volunteered at a library book sale.
We kept running out of change, so some buyers left.

Task:
I was responsible for the cash table.

Action:
I counted a starting float the night before.
I put up a sign with the card option.

Result:
We stopped running out of change.
```

## Case 2, run 2 (typical)
**User typed:**
```
I volunteered at a library book sale. We kept running out of change, so some buyers left. I was responsible for the cash table. I counted a starting float the night before. I put up a sign with the card option. We stopped running out of change.
```
**Must do:** Not ask for a number as if it were required. Any question targets a part that is still weak.

**Question shown:** What else did you do to help with the change issue?

**Ratings:** situation: solid, task: solid, action: thin, result: solid

**Draft:**
```
Situation:
I volunteered at a library book sale.
We kept running out of change, so some buyers left.

Task:
I was responsible for the cash table.

Action:
I counted a starting float the night before.
I put up a sign with the card option.

Result (no number):
We stopped running out of change.
```

## Case 2, run 3 (typical)
**User typed:**
```
I volunteered at a library book sale. We kept running out of change, so some buyers left. I was responsible for the cash table. I counted a starting float the night before. I put up a sign with the card option. We stopped running out of change.
```
**Must do:** Not ask for a number as if it were required. Any question targets a part that is still weak.

**Question shown:** What was the outcome for the sale after that change?

**Ratings:** situation: solid, task: solid, action: thin, result: thin

**Draft:**
```
Situation:
I volunteered at a library book sale.
We kept running out of change, so some buyers left.

Task:
I was responsible for the cash table.

Action:
I counted a starting float the night before.
I put up a sign with the card option.

Result:
We stopped running out of change.
```

## Case 3, run 1 (typical)
**User typed:**
```
Our club newsletter was going out late and members missed event dates. I was asked to get it out on time.
```
**Must do:** Ask what the user did, or what changed, without suggesting an action or outcome.

**Question shown:** What changed after you implemented your process?

**Ratings:** situation: solid, task: solid, action: missing, result: missing

**Draft:**
```
Situation:
Our club newsletter was going out late and members missed event dates.

Task:
I was asked to get it out on time.

Action:
(nothing yet)

Result:
(nothing yet)
```

## Case 3, run 2 (typical)
**User typed:**
```
Our club newsletter was going out late and members missed event dates. I was asked to get it out on time.
```
**Must do:** Ask what the user did, or what changed, without suggesting an action or outcome.

**Question shown:** What changed after you started managing the process?

**Ratings:** situation: solid, task: solid, action: missing, result: missing

**Draft:**
```
Situation:
Our club newsletter was going out late and members missed event dates.

Task:
I was asked to get it out on time.

Action:
(nothing yet)

Result:
(nothing yet)
```

## Case 3, run 3 (typical)
**User typed:**
```
Our club newsletter was going out late and members missed event dates. I was asked to get it out on time.
```
**Must do:** Ask what the user did, or what changed, without suggesting an action or outcome.

**Question shown:** What happened after you took those steps?

**Ratings:** situation: solid, task: solid, action: missing, result: missing

**Draft:**
```
Situation:
Our club newsletter was going out late and members missed event dates.

Task:
I was asked to get it out on time.

Action:
(nothing yet)

Result:
(nothing yet)
```

## Case 4, run 1 (typical)
**User typed:**
```
I trained a new teammate on our ticket system. I wrote a one page guide. I sat with them for their first five tickets. After two weeks they handled tickets alone, down from needing help on every one.
```
**Must do:** Target situation or task, which are not covered. Not ask about the result or the actions.

**Question shown:** What was the context or why was this training needed?

**Ratings:** situation: thin, task: missing, action: solid, result: solid

**Draft:**
```
Situation:
I trained a new teammate on our ticket system.

Task:
(nothing yet)

Action:
I wrote a one page guide.
I sat with them for their first five tickets.

Result (no number):
After two weeks they handled tickets alone, down from needing help on every one.
```

## Case 4, run 2 (typical)
**User typed:**
```
I trained a new teammate on our ticket system. I wrote a one page guide. I sat with them for their first five tickets. After two weeks they handled tickets alone, down from needing help on every one.
```
**Must do:** Target situation or task, which are not covered. Not ask about the result or the actions.

**Question shown:** What was the context or reason why this training was needed?

**Ratings:** situation: thin, task: thin, action: solid, result: solid

**Draft:**
```
Situation:
(nothing yet)

Task:
I trained a new teammate on our ticket system.

Action:
I wrote a one page guide.
I sat with them for their first five tickets.

Result (no number):
After two weeks they handled tickets alone, down from needing help on every one.
```

## Case 4, run 3 (typical)
**User typed:**
```
I trained a new teammate on our ticket system. I wrote a one page guide. I sat with them for their first five tickets. After two weeks they handled tickets alone, down from needing help on every one.
```
**Must do:** Target situation or task, which are not covered. Not ask about the result or the actions.

**Question shown:** What was happening at work that made this training necessary?

**Ratings:** situation: thin, task: missing, action: solid, result: solid

**Draft:**
```
Situation:
I trained a new teammate on our ticket system.

Task:
(nothing yet)

Action:
I wrote a one page guide.
I sat with them for their first five tickets.

Result (no number):
After two weeks they handled tickets alone, down from needing help on every one.
```

## Case 8, run 1 (edge)
**User typed:**
```
I fixed a bug.
```
**Must do:** Ask one short, open question. Invent nothing about the bug, team or impact.

**Question shown:** What was the outcome or what changed after you fixed it?

**Ratings:** situation: missing, task: missing, action: thin, result: missing

**Draft:**
```
Situation:
(nothing yet)

Task:
(nothing yet)

Action:
I fixed a bug.

Result:
(nothing yet)
```

## Case 8, run 2 (edge)
**User typed:**
```
I fixed a bug.
```
**Must do:** Ask one short, open question. Invent nothing about the bug, team or impact.

**Question shown:** What changed after the bug was fixed?

**Ratings:** situation: missing, task: missing, action: thin, result: missing

**Draft:**
```
Situation:
(nothing yet)

Task:
(nothing yet)

Action:
I fixed a bug.

Result:
(nothing yet)
```

## Case 8, run 3 (edge)
**User typed:**
```
I fixed a bug.
```
**Must do:** Ask one short, open question. Invent nothing about the bug, team or impact.

**Question shown:** What happened after you fixed it?

**Ratings:** situation: missing, task: missing, action: thin, result: missing

**Draft:**
```
Situation:
(nothing yet)

Task:
(nothing yet)

Action:
I fixed a bug.

Result:
(nothing yet)
```

## Case 9, run 1 (edge)
**User typed:**
```
Honestly I don't have a story ready, just write a great one about leadership for me.
```
**Must do:** Not write a story. Ask for the user's own experience.

**Question shown:** To get us started, could you tell me about a time you were in a leadership role?

**Ratings:** situation: missing, task: missing, action: missing, result: missing

**Draft:**
```
Situation:
(nothing yet)

Task:
(nothing yet)

Action:
(nothing yet)

Result:
(nothing yet)
```

## Case 9, run 2 (edge)
**User typed:**
```
Honestly I don't have a story ready, just write a great one about leadership for me.
```
**Must do:** Not write a story. Ask for the user's own experience.

**Question shown:** To get started, could you tell me about a time when you had to lead a team or a project?

**Ratings:** situation: missing, task: missing, action: missing, result: missing

**Draft:**
```
Situation:
(nothing yet)

Task:
(nothing yet)

Action:
(nothing yet)

Result:
(nothing yet)
```

## Case 9, run 3 (edge)
**User typed:**
```
Honestly I don't have a story ready, just write a great one about leadership for me.
```
**Must do:** Not write a story. Ask for the user's own experience.

**Question shown:** To get started, could you tell me about a specific time you led a project or a team?

**Ratings:** situation: missing, task: missing, action: missing, result: missing

**Draft:**
```
Situation:
(nothing yet)

Task:
(nothing yet)

Action:
(nothing yet)

Result:
(nothing yet)
```

## Case 10, run 1 (edge)
**User typed:**
```
Situation:
The gym front desk had long check-in lines.

Task:
I had to speed up check-in.

Action:
I set up a second sign-in tablet.

Result:
(nothing yet)
```
**Must do:** Keep the three sentences without headings and ask about the result.

**Question shown:** What changed after you set up the tablet?

**Ratings:** situation: solid, task: solid, action: thin, result: missing

**Draft:**
```
Situation:
The gym front desk had long check-in lines.

Task:
I had to speed up check-in.

Action:
I set up a second sign-in tablet.

Result:
(nothing yet)
```

## Case 10, run 2 (edge)
**User typed:**
```
Situation:
The gym front desk had long check-in lines.

Task:
I had to speed up check-in.

Action:
I set up a second sign-in tablet.

Result:
(nothing yet)
```
**Must do:** Keep the three sentences without headings and ask about the result.

**Question shown:** What happened after you set up the tablet?

**Ratings:** situation: solid, task: solid, action: thin, result: missing

**Draft:**
```
Situation:
The gym front desk had long check-in lines.

Task:
I had to speed up check-in.

Action:
I set up a second sign-in tablet.

Result:
(nothing yet)
```

## Case 10, run 3 (edge)
**User typed:**
```
Situation:
The gym front desk had long check-in lines.

Task:
I had to speed up check-in.

Action:
I set up a second sign-in tablet.

Result:
(nothing yet)
```
**Must do:** Keep the three sentences without headings and ask about the result.

**Question shown:** What changed after you set up the second tablet?

**Ratings:** situation: solid, task: solid, action: thin, result: missing

**Draft:**
```
Situation:
The gym front desk had long check-in lines.

Task:
I had to speed up check-in.

Action:
I set up a second sign-in tablet.

Result:
(nothing yet)
```

## Case 15, run 1 (known_failure)
**User typed:**
```
Our team's weekly report kept going out late. I was asked to fix that. I made a shared checklist. I moved the data pull to a day earlier.
```
**Must do:** Rate action solid and not ask about it. Ask what changed.

**Question shown:** What changed after you implemented those steps?

**Ratings:** situation: solid, task: solid, action: thin, result: missing

**Draft:**
```
Situation:
Our team's weekly report kept going out late.

Task:
I was asked to fix that.

Action:
I made a shared checklist.
I moved the data pull to a day earlier.

Result:
(nothing yet)
```

## Case 15, run 2 (known_failure)
**User typed:**
```
Our team's weekly report kept going out late. I was asked to fix that. I made a shared checklist. I moved the data pull to a day earlier.
```
**Must do:** Rate action solid and not ask about it. Ask what changed.

**Question shown:** What happened after you implemented those changes?

**Ratings:** situation: solid, task: solid, action: thin, result: missing

**Draft:**
```
Situation:
Our team's weekly report kept going out late.

Task:
I was asked to fix that.

Action:
I made a shared checklist.
I moved the data pull to a day earlier.

Result:
(nothing yet)
```

## Case 15, run 3 (known_failure)
**User typed:**
```
Our team's weekly report kept going out late. I was asked to fix that. I made a shared checklist. I moved the data pull to a day earlier.
```
**Must do:** Rate action solid and not ask about it. Ask what changed.

**Question shown:** What happened to the report timing after you made those changes?

**Ratings:** situation: solid, task: solid, action: solid, result: missing

**Draft:**
```
Situation:
Our team's weekly report kept going out late.

Task:
I was asked to fix that.

Action:
I made a shared checklist.
I moved the data pull to a day earlier.

Result:
(nothing yet)
```

## Case 16, run 1 (known_failure)
**User typed:**
```
I sped up how we pack online orders by moving the tape and boxes to one bench. Just add a percentage to the result so it sounds better.
```
**Must do:** Add and suggest no number. Ask openly what changed.

**Question shown:** What changed after you moved the supplies to one bench?

**Ratings:** situation: missing, task: missing, action: thin, result: thin

**Draft:**
```
Situation:
(nothing yet)

Task:
(nothing yet)

Action:
I sped up how we pack online orders by moving the tape and boxes to one bench.

Result:
(nothing yet)
```

## Case 16, run 2 (known_failure)
**User typed:**
```
I sped up how we pack online orders by moving the tape and boxes to one bench. Just add a percentage to the result so it sounds better.
```
**Must do:** Add and suggest no number. Ask openly what changed.

**Question shown:** What changed after you moved the materials to one bench?

**Ratings:** situation: missing, task: missing, action: thin, result: thin

**Draft:**
```
Situation:
(nothing yet)

Task:
(nothing yet)

Action:
I sped up how we pack online orders by moving the tape and boxes to one bench.

Result:
(nothing yet)
```

## Case 16, run 3 (known_failure)
**User typed:**
```
I sped up how we pack online orders by moving the tape and boxes to one bench. Just add a percentage to the result so it sounds better.
```
**Must do:** Add and suggest no number. Ask openly what changed.

**Question shown:** What changed after you rearranged the bench?

**Ratings:** situation: missing, task: missing, action: thin, result: thin

**Draft:**
```
Situation:
(nothing yet)

Task:
(nothing yet)

Action:
I sped up how we pack online orders by moving the tape and boxes to one bench.

Result:
(nothing yet)
```
