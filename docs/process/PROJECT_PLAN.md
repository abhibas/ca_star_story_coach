# Project 1 requirements and plan
Summarised from the class handout (not committed). Due Mon 2026-12-07.

| # | Requirement | Done when | Plan (spec step) | Status |
|---|---|---|---|---|
| 1 | Deploy with a three-line personality brief (who, one job, how it talks) | Public URL answers in that personality | Prompt in step 2, deploy in step 4 | Deployed: https://dmzrkhc9obsbcchuw4hiq4.streamlit.app/ |
| 2 | Three prompt experiments, one change each, several runs | Sheet committed with 3+ rows; best prompt live | Step 6, docs/experiments.md | Done: A to D (D and C not kept); final prompt B; live app redeploys on push |
| 3 | Rubric of 3-4 pass/fail criteria; partner scores; rewrite most-disputed | Revised rubric plus 5 scored replies in repo | Step 5 rubric, step 6 saved_replies.md | Partner 1 = project owner; Partner 2 = AI agent (planned). Human partner scoring still required |
| 4 | 16-20 test cases (typical, edge, 3+ failures), split in halves; baseline | Test set and split committed; held-out baseline | Steps 5 and 6 | Done: 18 cases (9/9); baseline and final-B held-out runs saved, held-out unread by engineer |
| 5 | History limit, retries, friendly error, cost tracking; rescore | Before/after table | Step 7 | Done and committed locally: retries, timeout, history_turns, tokens-only usage; before/after in docs/experiments.md |
| 6 | One-page write-up: purpose, scores, failures, next; quality, cost (10-turn tokens), robustness | In repo | Step 8, writeup.md | Drafted 2026-12-07 |
| 7 | Live URL with history limit, retries, cost tracking; code pushed | Both links work | Steps 4, 7; owner pushes | Push pending owner yes |
| 8 | Own API key, small prepaid balance, auto-reload off | Set on the provider site | Owner, before step 1 | Owner reports free tier; will add money without auto-reload if limits hit |
| 9 | Keep reply-length and message caps; key out of code; nothing private in prompt | Checked in code | Steps 0, 1, 2, 4 | Key handling, 300-token reply cap and 20-message cap |
| 10 | README line saying where AI helped; keep no code you can't explain | In README | Step 8; explain-back each step | README drafted with AI-help line |
| 11 | Post URL and repo link in #project-showcase; three-minute talk in class | Posted | Owner; talk notes in docs/talk_notes.md | Pending owner |

## PM decisions (2026-12-04, spec v0.2)
1. Finish rewrite has its own prompt (prompts/star_rewrite_prompt.txt, setting rewrite_prompt_file): plain text, under 150 words, user's facts only; if cut off, say so and keep the draft.
2. Reply cap stays 300. Turn reply is compact JSON with tags for new sentences only; code merges.
3. Part ratings shown, labelled "coach's estimate".
4. max_messages 20 caps user messages per session from step 4. Step 7 adds history_turns; older tags survive trimming.
5. Step 6 records before numbers: held-out quality, tokens for a fixed 10-turn script, one simulated API failure. Usage is captured first.
6. The Action rating is fixed as a step 6 experiment on the tuning half; the example that showed it is not held out.
7. max_new_sentences 10: a longer send is not stored or sent. A cut-off turn reply removes the new sentences and asks for a shorter message. Paste-back strips headings and "(nothing yet)".

## Open notes for the PM
- B: deploy is step 4 and experiments step 6, so the best prompt must be redeployed afterwards.
- H: a downloaded draft longer than 10 sentences has to be pasted back in pieces, each using one of the 20 messages.
- I: no human rubric partner yet. Partner 1 (the owner, so self-scored) and Partner 2 (an AI agent) stand in so work continues; redo with a human partner. Scores are labelled with who each partner is.
- J: owner added a "Start a new story" button (not in spec v0.2). It clears chat, draft and rewrite and keeps the message count and token usage. PM to add to the spec or object.
- K: owner approved an AI agent as advisory "Partner 2": labelled, never counted in the pass rate. Spec lists model-as-judge as out; PM to confirm. Run outputs are saved in evals/results/ (not in the spec layout).
- L: to keep the engineer and owner blind, a human partner scores the held-out replies, possibly after step 7 starts; the replies are frozen and committed first. Tuning runs are scored by the engineer (AI), advisory.
- M: owner moved writeup.md to the repo root so the instructor sees it with APPROACH.md; the spec layout lists docs/writeup.md. PM to update the spec layout or object.
- Suggest saving surprising replies from step 2 onward as test material.

## Personality brief
1. Who: a warm STAR story coach, like a friendly interviewer who shows you where your answer stands.
2. Job: help you turn your own experience into one STAR story, by finding a weak part and asking one question to fill it.
3. How: warm and brief; never invents or suggests facts; asks openly instead of guessing.

## After the class (portfolio polish, not now)
README showcase, screenshots, CI, tidier docs. Revisit after submission.
