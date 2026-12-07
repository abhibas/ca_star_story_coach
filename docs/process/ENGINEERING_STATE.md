# Engineering state (newest first)

## 2026-12-07: Docs reorganised, wording revised
- Later same day: APPROACH.md moved to the repo root; agent-layer and AI-evaluation sections added to APPROACH.md and the README; local path removed from docs/process/SETUP.md; write-up now has the three-number before/after table (held-out pass rate pending human scoring). Scan: no keys in files or history; remaining personal items are the GitHub username and the commit author email.
- Done: working docs moved to docs/process/ (approach, learning, review questions, state log, handoff, plan, roadmap, setup, experiment walkthrough, talk notes); docs/ keeps the files the spec names (rubric, experiments, saved_replies, writeup). All references updated; CLAUDE.md v0.7. AI-help line rewritten (owner as PM of a PM agent and an engineer agent; no claim to explain every file); APPROACH.md reworded and neutral; scoring wording made positive; portfolio-conversion note added to ROADMAP.
- Verified: a script found no broken file paths in the markdown files; no "can explain every file" claim remains.
- Not verified: owner review of the drafts; nothing committed or pushed.
- Surprises: none.

## 2026-12-07: Wrap-up drafts and trim check
- Done: trim_check command; trimming on vs off, 3 runs each; README, writeup.md, APPROACH.md, docs/saved_replies.md (interim AI scorer), docs/talk_notes.md, rubric Right target wording, PROJECT_PLAN statuses, LEARNING and REVIEW_QUESTIONS entries.
- Verified: trim check results in docs/experiments.md (on-vs-off agreement about equal to run-to-run agreement; about 3% fewer input tokens over messages 6-10).
- Not verified: human partner scores; real-vendor failures; the live app after push; owner has not reviewed the drafts. Nothing pushed.
- Surprises: ratings agree only about 40% across runs of the same setup, trimming or not.

## 2026-12-06: Step 7e, rescore and before/after table
- Done: tuning half rerun on prompt B with the step 7 code; before/after table in docs/experiments.md (quality, ten-turn tokens, API failures).
- Verified: run_evals.py score: one question 27/27, right target 24/27, invented facts 24/27, control 27/27, all four 21/27 (B before: 22/27); no unreadable replies; the same two failure cases.
- Not verified: trimming effect on quality in long conversations (tuning cases are one message); real-vendor failures; partner scores; nothing from step 7 is pushed or live.
- Surprises: none. Explain-back question for step 7 is pending.

## 2026-12-06: Step 7d, usage log (tokens only)
- Done: turn.usage_summary(state) (calls, API retries, input and output tokens); a caption in the app under "Messages used"; ten_turns result now reports API retries. One test added (24 pass). No prices used: owner chose tokens only.
- Verified: 24 unit tests pass; the app's first screen runs with no exceptions (Streamlit AppTest).
- Not verified: the new caption on a screen with real usage (first screen has none); the live app; cost in money.
- Surprises: none.

## 2026-12-06: Step 7c, history trimming
- Done: new setting history_turns (5) in settings.json; each sentence records its message number; model_input replaces sentences older than 5 messages with one line listing the tagged ids per part and the current ratings. Code keeps every sentence and tag. 4 new tests (23 pass).
- Verified (real model, same 10-message script, prompt B): before 9011 in / 1407 out, 11 calls; after 8861 in / 1213 out, 11 calls. Input per turn call: before grows 750 to 986; after levels off near 905 from message 6. Neither run had problems. Same sentences in both drafts.
- Not verified: the drafts are not identical: after run also filed "I do not have a number for it." under Result, before did not. Cause unproven: single runs, the model varies between runs, so this may be noise rather than trimming. Quality on long real conversations; the saving is small on 10 short messages because the fixed system prompt (about 700 tokens) dominates.
- Surprises: output tokens differed by 14% between runs with no code relevance, so compare input tokens only.

## 2026-12-06: Step 7b, retries and timeout
- Done: coach/llm.py now has a 30 s timeout and up to 2 retries (waits 1 s, 2 s) for connection errors, timeouts, 408, 429 and 5xx; 4xx and empty replies are not retried; a 503 now says the service is having trouble (no setup_check advice); results carry "attempts"; usage entries record it. tests/test_llm.py (6 tests) uses the fake provider.
- Verified: 19 unit tests pass (unittest). After results (evals/results/*after_step7b_api_failure.md): fail_once_503 now recovers (2 requests, normal question); always_503 and 429 make 3 requests then a friendly message; 401 and empty make 1 request; hang times out after 93 s (3 x 30 s plus waits).
- Not verified: real vendor behaviour; the app screen with a retry in progress; 93 s is a long wait for a user (trade-off: fewer false failures, slower real outage).
- Surprises: none beyond the long hang time.

## 2026-12-06: Step 7a, "before" API failure results
- Done: evals/fake_provider.py (modes: ok, fail_once_503, always_503, rate_429, bad_key_401, hang, empty); api_failure in run_evals.py now runs every mode plus the unreachable address, using a fake key and model name so the real key is never sent. Before result saved: evals/results/*before_step7_api_failure.md.
- Verified (current code, no retries): every failure shows a message, keeps the user's text and shows no question; each provider mode received exactly 1 request (no retries); 503 fails once still ends in an error; hang waits past 15 s because the client has no timeout; ok mode returns a normal question. Unit tests still pass.
- Not verified: real-vendor behaviour (simulated only); after-step-7 numbers.
- Surprises: a 503 shows "Run: python setup_check.py", which is wrong advice for a temporary outage; fix the wording in 7b.

## 2026-12-06: Experiment D, held-out run on B
- Done: held-out run on final prompt B (27 calls, replies not opened; partner sheet built); experiment D (action count) run on tuning, scored by the engineer (AI, advisory); docs updated; error-code and few-shot notes added to LEARNING.md.
- Verified: D scores one question 27/27, right target 24/27, invented facts 24/27, control 27/27, all four 21/27. Two-action cases rated solid: v1 1/12, A 8, B 7, C 8, D 5. Prompt file confirmed back to B.
- Not verified: partner scores; live app; no fake-server or retry work yet (step 7).
- Surprises: case 2 Action stays thin 3/3 in all five versions; D lowered case 1 Action to 1/3. Not committed.

## 2026-12-06: Step 6, experiment C
- Done: walkthrough of A and B given to the owner; experiment C run on the tuning half (3 runs) and scored by the engineer (AI, advisory); experiments.md and walkthrough updated.
- Verified: run_evals.py score: one question 27/27, right target 24/27, no invented facts 23/27, control 27/27, all four 20/27. Case 2 Result rated solid 3/3.
- Not verified: owner's understanding of A and B (answers pending); no human check; held-out replies not opened; owner chose to keep B: the prompt file was reverted to B (no C text); docs and result file uncommitted.
- Surprises: case 2 Result was already solid after A, so C had little to fix; Action stays thin in every version. No unreadable replies this run. Final prompt kept at B (f8c8aa3d, confirmed by hash). Owner questions and PM interview practice added to docs/process/REVIEW_QUESTIONS.md. Held-out run on B not done yet.

## 2026-12-05: Experiment B and walkthrough pushed
- Done: owner approved commit and push of everything through experiment B; the live app's prompt is now A plus B after redeploy.
- Verified: see the commit output reported in chat.
- Not verified: live app behaviour with the new prompt; held-out "after" not run.
- Surprises: none.

## 2026-12-05: Handoff prepared
- Done: docs/process/experiment_walkthrough.md (examples per criterion, word diffs v1 to A to B); HANDOFF.md; CLAUDE.md v0.6; review questions added.
- Verified: diffs generated with git; example scores copied from the already scored result files.
- Not verified: experiment B is uncommitted; nothing pushed.
- Surprises: none.

## 2026-12-05: Step 6, experiment B
- Done: step 6 progress committed as a05bbac (not pushed); experiment B run on top of A and scored by the engineer (AI, advisory).
- Verified: pass rates by run_evals.py score (see below); docs/experiments.md updated.
- Not verified: no human check of tuning scores; B is uncommitted; nothing pushed or live.
- Surprises: one unreadable reply again (29 calls for 27 runs).

## 2026-12-05: Step 6, experiment A
- Done: tuning run on v1 and on experiment A with the real model; engineer scored both; docs/experiments.md, docs/process/HANDOFF.md, review file, CLAUDE.md v0.5.
- Verified: pass rates computed by run_evals.py score: v1 18/27, A 20/27. Action rated solid with two actions: 1/12 to 8/12 (counted by the engineer).
- Not verified: no human check of the tuning scores; held-out not scored; experiment A not committed or live.
- Surprises: case 3 questions assume steps never given, both versions; one false "solid" on a one-action case after A; v1 needed 31 calls for 27 runs, including one unreadable reply.

## 2026-12-04: Step 6, baseline runs (unscored)
- Done: owner ran held-out (9 cases, 3 runs), ten_turns and api_failure; printable score sheet generated (evals/results/baseline_scoresheet.html); docs/process/REVIEW_QUESTIONS.md.
- Verified from result files: model google/gemma-4-26b-a4b-it:floor, prompt 9a32ea85. Held-out: 29 calls for 27 runs, 20423 in / 3433 out; code "one question" fails: case 11 runs 1 and 3, case 17 run 2. Ten turns: 13524 tokens (11527 in, 1997 out), 15 calls, message 9 unreadable after retry. API failure: friendly message, text kept, no question. Engineer read only the held-out header and score table, not the replies.
- Not verified: no human scores yet. Not committed.
- Surprises: ten messages needed 14 turn calls, so bad replies and retries are more common than the 3-call checks showed; cause unknown because raw replies are not saved. An unscored copy named ..._scored_test.md is in evals/results.

## 2026-12-04: Step 6, evaluation runner
- Done: evals/run_evals.py (cases, score, ten_turns, api_failure); CLAUDE.md v0.4; agent partner recorded as advisory.
- Verified: against a fake local model, without .env: held-out run, scoring (refuses blanks, counts passes), ten messages plus Finish (11 calls), simulated failure, and stop with nothing saved when the provider is unreachable.
- Not verified: any real-model run; no scores yet. Not committed.
- Surprises: none.

## 2026-12-04: Step 5, closed
- Done: owner accepted the engineer's 18 cases and approved commit and push; roadmap note on PM-authored test sets.
- Verified: see the entry below.
- Not verified: no case run against the model yet.
- Surprises: none.

## 2026-12-04: Step 5, rubric and test set
- Done: docs/rubric.md; evals/test_set.json; learning entry. Button colour pushed as fb284b3.
- Verified by script: 18 cases, unique ids, spec keys only; tuning 9 / held out 9; typical 4/3, edge 3/4, known failure 2/2; longest input 6 sentences; pasted-story case strips headings.
- Not verified: no case has been run against the model. Step 5 not committed.
- Surprises: all 18 cases were drafted by the engineer; the owner has not written or reviewed any yet. The engineer wrote the held-out half and will help tune, so it is not fully blind.

## 2026-12-04: Step 4, button colour
- Done: "Start a new story" uses the primary style.
- Verified: 13 tests pass; simulated click still clears the story.
- Not verified at commit time: appearance on the public app.
- Surprises: none.

## 2026-12-04: Step 4, new-story button
- Done: turn.new_story() and a "Start a new story" button; keeps message count and usage. One test added.
- Verified: 13 tests pass; Streamlit AppTest click: story, chat, rewrite and box cleared, count kept.
- Not verified at commit time: the button on the public app. Owner decision, not yet in the spec.
- Surprises: owner's rubric practice matched on 3 of 4; "does not apply passes" was the miss.

## 2026-12-04: Step 4, button style
- Done: Send, Finish and Download use the primary style; Skip stays outlined. Partner naming recorded.
- Verified: app script runs with no exceptions (Streamlit AppTest, first screen); 12 tests pass.
- Not verified at commit time: appearance on the public app.
- Surprises: none.

## 2026-12-04: Step 4, deployed
- Done: owner deployed to https://dmzrkhc9obsbcchuw4hiq4.streamlit.app/ and set Python to 3.13 (it started on 3.14).
- Verified: engineer loaded the public URL in a browser: title, opening line and controls shown; nothing sent. Owner reports a conversation completes and the draft downloads.
- Not verified: paste-back and rewrite honesty on the public app. These log edits are not committed.
- Surprises: no rubric partner yet; the owner will stand in for now.

## 2026-12-04: Step 4, real conversation
- Done: owner ran the app locally with the real model.
- Verified: terminal shows the app started on localhost:8501 with no errors in the lines read. Owner reports the 10-message conversation "went fine".
- Not verified by the engineer: message count, cut-offs, rewrite length and honesty, download and paste-back (no details reported). Commit and deploy pending.
- Surprises: none reported.

## 2026-12-04: Step 4, real 3-call check
- Done: owner ran the 3-call check and started the app command; owner explained session_state (LEARNING.md).
- Verified: terminal read: single-line JSON in expected shape on reading, 3 of 3, no cut-off. Tokens in/out: 704/146, 704/174, 704/153.
- Not verified: 10-turn conversation (the terminal shows Streamlit waiting at its first-run email prompt); rewrite; download; commit; deploy.
- Surprises: action rated thin in all 3 runs; run 1 rated action thin without asking about it; task rating varied.

## 2026-12-04: Step 4, app built (not deployed)
- Done, in spec v0.2 order: compact new-only tags with merge; 20-message cap, 10-sentence limit, token usage saved per call; rewrite prompt, setting and finish(); streamlit_app.py; fake-model tests. PM decisions recorded in PROJECT_PLAN.md. SPEC.md v0.2 is the PM's edit, not the engineer's.
- Verified: 12 tests pass. In a browser against a fake local model (no .env, values from Streamlit secrets): send, one question shown, Skip, long send kept in box and not counted, cut-off reply, paste-back strips headings, Finish shows rewrite, session resets on refresh.
- Not verified: real model (3-call check, 10-turn conversation, rewrite quality and length); clicking Download; the 20-message screen state in a browser (cap covered by test); deploy.
- Choices where the spec is silent: after a cut-off, all new sentences (including ones from earlier failed sends) are removed and put back in the box; after Finish no question shows, and sending again resumes; rewrite gets the draft as input; draft lists one sentence per line; llm.py now returns an empty reply instead of raising, so its tokens and cut-off flag are kept.
- Surprises: a draft over 10 sentences must be pasted back in pieces.

## 2026-12-04: Step 3, owner-written test
- Done: owner added test_solid_part_is_not_asked; engineer fixed it at the owner's request (placement inside another call, two values).
- Verified: 6 tests pass. In a scratch copy, setting result back to "thin" makes the new test fail as expected.
- Not verified: not committed.
- Surprises: SyntaxError from pasting a method inside an unfinished call.

## 2026-12-04: Step 3, real check and trimmed tests
- Done: tests trimmed from 12 to 5 at the owner's request; owner explained model vs code (LEARNING.md).
- Verified: 5 tests pass. Owner's 3-call run with the changed prompt, read from the terminal: JSON in expected shape 3 of 3, no cut-off. Tokens in/out: 655/245, 655/127, 655/123.
- Not verified: no longer tested: solid part not asked, answer stored with its question, one retry succeeding, unknown sentence id, model error keeps text. Real multi-turn conversation. Not committed.
- Surprises: ratings differ between runs (situation and task: thin once, solid twice); action thin 3 of 3 again; run 1 rated action thin but asked no action question.

## 2026-12-04: Step 3, turn loop
- Done: coach/turn.py; tests/test_turn.py (stdlib unittest); prompt now explains "Asked:" context lines.
- Verified: 12 tests pass with a fake model, no key.
- Not verified: real model with the changed prompt (3-call check to rerun); a real multi-turn conversation; explain-back; not committed.
- Choices where the spec is silent: tests/ folder; question sent as context; code fences stripped; every shown question counts toward 6; skipped part held for the next turn; "no number" means no digits in Result sentences; sentences split on . ! ? and new lines; model errors are not retried until step 7.
- Surprises: none.

## 2026-12-04: Step 2, real 3-run check
- Done: owner ran ask.py three times on invented notes with the prompt.
- Verified: terminal read; JSON transcribed and checked: valid shape in 3 of 3; no code fences; no cut-off; no invented facts seen on reading. Tokens in/out: 611/151, 611/147, 611/242.
- Not verified: any other input; commit pending owner's yes.
- Surprises (not fixed): (1) action rated thin in 3 of 3 although the notes give two specific actions, so by the spec's rule it should be solid; (2) run 3 asked "Why was the report being late?", awkward and aimed at cause, not why it mattered; (3) run 3 pretty-printed the JSON and used 242 of 300 tokens on only four sentences, so longer notes risk cut-off. Candidates for test cases and step 6 experiments.

## 2026-12-04: Step 2, system prompt
- Done: prompts/star_coach_prompt.txt; missing prompt file is now a plain error; docs/process/ROADMAP.md; CLAUDE.md v0.3; brief, learning entry and status updated. One question per turn kept.
- Verified: against a fake server in a copy without .env: missing prompt error; system and user messages sent with a 300 cap.
- Not verified: 3-of-3 valid JSON with the real model; not committed.
- Surprises: the owner's run before the prompt existed (3 runs, 59 tokens in) returned long rewrites with unstated outcomes, each cut off at 300 tokens. Useful as a "before" example.

## 2026-12-04: Step 1, explain-back
- Done: owner explained the model call; corrections logged in LEARNING.md; PROJECT_PLAN status updated. Owner keeps the current model and will revisit if limits hit.
- Verified: see the entries below.
- Not verified: OpenRouter balance and charges; commit pending owner's yes.
- Surprises: none.

## 2026-12-04: Step 1, live check
- Done: owner ran ask.py with the real key.
- Verified: terminal output read: reply to "hi", 14 tokens in, 10 out, no cut-off warning. setup_check.py output shows model google/gemma-4-26b-a4b-it:floor at openrouter.ai.
- Not verified: charges or balance on OpenRouter; explain-back; not committed.
- Surprises: the model in use is not a ":free" variant, although the owner expected the free tier.

## 2026-12-04: Step 1, model call
- Done: settings.json, coach/__init__.py, coach/llm.py, ask.py. Library auto-retries off until step 7; system prompt sent only if its file exists (until step 2); max_messages stored, not enforced.
- Verified: in a copy without .env, against a fake local server: missing key, missing argument, success, cut-off, 429, 401 and unreachable all gave the expected output.
- Not verified: live call with the real key (owner); explain-back; not committed.
- Surprises: none in code. The default model name ends ":floor", which is not OpenRouter's ":free" variant.

## 2026-12-04: Step 0, closed
- Done: owner explained back why keys stay out of git (logged in LEARNING.md); owner approved the first commit and push.
- Verified: see the entry below; files scanned for key patterns before commit.
- Not verified at commit time: the push itself.
- Surprises: none.

## 2026-12-04: Step 0, setup check
- Done: owner added the key to .env and ran setup_check.py; owner chose to keep the current git email public.
- Verified: .env is ignored; the key line in .env.example is blank; git email in effect matches the owner's choice. setup_check.py pass is as reported by the owner.
- Not verified: push access to origin. Explain-back and first commit pending.
- Surprises: none.

## 2026-12-04: Step 0, repo skeleton
- Done: git init (main), origin added; .env.example, requirements.txt, setup_check.py (adapted from the class repo); .venv with requirements; CLAUDE.md v0.2; docs/process/PROJECT_PLAN.md and docs/process/LEARNING.md. Nothing committed or pushed.
- Verified: requirements installed and import (openai 3.63.0, streamlit 1.68.0); setup_check.py compiles; PDF shows as ignored.
- Not verified: setup_check.py run (owner, needs key); model name still valid; push access to origin.
- Surprises: gh is not installed; CLAUDE.md already existed; the handout has requirements the spec does not cover (PROJECT_PLAN gaps).
