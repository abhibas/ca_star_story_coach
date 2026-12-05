# Project 1 requirements and plan
Summarised from the class handout (not committed). Due Mon 2026-12-07.

| # | Requirement | Done when | Plan (spec step) | Status |
|---|---|---|---|---|
| 1 | Deploy with a three-line personality brief (who, one job, how it talks) | Public URL answers in that personality | Prompt in step 2, deploy in step 4 | Brief written, in the prompt (step 2) |
| 2 | Three prompt experiments, one change each, several runs | Sheet committed with 3+ rows; best prompt live | Step 6, docs/experiments.md | Not started; gap B |
| 3 | Rubric of 3-4 pass/fail criteria; partner scores; rewrite most-disputed | Revised rubric plus 5 scored replies in repo | Step 5 rubric, step 6 saved_replies.md | Needs a partner |
| 4 | 16-20 test cases (typical, edge, 3+ failures), split in halves; baseline | Test set and split committed; held-out baseline | Steps 5 and 6 | Not started |
| 5 | History limit, retries, friendly error, cost tracking; rescore | Before/after table | Step 7 | Not started; gap C |
| 6 | One-page write-up: purpose, scores, failures, next; quality, cost (10-turn tokens), robustness | In repo | Step 8, docs/writeup.md | Not started; gap C |
| 7 | Live URL with history limit, retries, cost tracking; code pushed | Both links work | Steps 4, 7; owner pushes | Not started |
| 8 | Own API key, small prepaid balance, auto-reload off | Set on the provider site | Owner, before step 1 | Owner reports free tier; will add money without auto-reload if limits hit |
| 9 | Keep reply-length and message caps; key out of code; nothing private in prompt | Checked in code | Steps 0, 1, 2, 7 | Key handling and 300-token reply cap in place; message cap at step 7 |
| 10 | README line saying where AI helped; keep no code you can't explain | In README | Step 8; explain-back each step | Ongoing |
| 11 | Post URL and repo link in #project-showcase; three-minute talk in class | Posted | Owner; talk drawn from writeup and LEARNING.md | Not started |

## Gaps to raise with the PM (spec not edited)
- A: the spec does not ask for the three-line personality brief. Now written (below); PM to note.
- E: owner decided feedback is shown as part ratings in the app (step 4). PM to confirm the added display.
- B: deploy is step 4 and experiments step 6, so the best prompt must be redeployed afterwards.
- C: the spec records only a quality baseline before step 7. "Before" numbers for 10-turn tokens and behaviour on API failure should be recorded then too.
- D: settings.json holds max_messages from step 1, but history limiting is step 7. Confirm it is unenforced until then, so "before" is honest.
- F: with a 300-token cap, a turn reply for longer notes may be cut off and fail to parse. PM to know.
- G: the Finish rewrite needs plain text but the one prompt file demands JSON. To settle in step 4.
- Suggest saving surprising replies from step 2 onward as test material.

## Personality brief
1. Who: a warm STAR story coach, like a friendly interviewer who shows you where your answer stands.
2. Job: help you turn your own experience into one STAR story, by finding a weak part and asking one question to fill it.
3. How: warm and brief; never invents or suggests facts; asks openly instead of guessing.

## After the class (portfolio polish, not now)
README showcase, screenshots, CI, tidier docs. Revisit after submission.
