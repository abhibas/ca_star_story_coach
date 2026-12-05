# STAR Story Coach: SPEC v0.2 (simple class version)
Owner: PM. Source: STAR coach BUILD_LOG (2026-11-30 to 12-03). Due: Mon 2026-12-07.

## Goal and scope
A Streamlit chat that helps a user turn their own words into one STAR story, one question at a time.
In: typed input, session-only state, download and paste back to continue.
Out: accounts, storage, voice, parked questions, final-reflection question, model-as-judge, CI.

## Layout
    streamlit_app.py            screen only
    coach/__init__.py
    coach/llm.py                model call, retry, usage
    coach/turn.py               turn loop, parts, queue, stop, draft
    prompts/star_coach_prompt.txt
    prompts/star_rewrite_prompt.txt
    settings.json               name, prompt_file, rewrite_prompt_file, max_reply_tokens 300, max_messages 20, max_new_sentences 10
    ask.py                      ask once, print reply
    setup_check.py              copied from the class repo
    evals/test_set.json, evals/run_evals.py
    docs/rubric.md, experiments.md, saved_replies.md, writeup.md
    requirements.txt, .env.example, README.md, .gitignore
Env names: LLM_API_KEY, LLM_BASE_URL, LLM_MODEL (.env locally, Streamlit secrets when deployed).
Use Path(__file__).parent for file paths. File docstrings give the run command.

## Turn loop
1. User sends text (an answer or anything else). Code stores it verbatim with the question it answered.
2. Model reads all sentences and returns compact JSON only, with tags for NEW sentences only:
       {"parts": {"situation": "missing|thin|solid", "task": "...", "action": "...", "result": "..."},
        "sentences": [{"id": 1, "part": "action"}],
        "questions": [{"part": "result", "question": "..."}]}
   Code numbers the user's sentences; the model returns ids only, never rewritten text.
   Code marks which sentences are new and merges new tags into saved ones. Re-tags of old sentences are
   ignored; unknown ids are rejected.
3. Code assembles the draft from the user's own sentences, grouped by part.
4. Queue: at most one candidate question per not-solid part. Order: result, action, situation, task.
   Show one. Skip sends it to the back.
5. Stop is a suggestion: all parts solid, or 6 questions asked. Finish is always available. The user may continue.
6. At Finish: one polished rewrite using only the user's facts. Uses
   star_rewrite_prompt.txt: plain text, under 150 words. If cut off, say so and keep the draft.
Bad JSON: retry once, then show a friendly message and keep the user's text. Failed sentences stay new for the next call.

## Limits, screen and download (v0.2)
- Keep the 300-token reply cap.
- max_messages: user messages per session, from step 4. Each send that calls the model counts, including
  paste-back and failed ones; Skip, Finish and retries do not. At 20, input closes; Finish and download work.
- A send with more than max_new_sentences is not stored or sent: the text stays in the box with a request to split it.
- If a turn reply is cut off, do not retry the same input: remove those new sentences and ask for a shorter message.
- Part ratings are shown, labelled "coach's estimate".
- Download is the draft only (the user's own sentences by part). On paste-back, code strips part headings and
  "(nothing yet)" before storing. The rewrite is shown on screen and is not part of the download.
- Save input and output tokens for every model call, including retries and the rewrite.
- Known limits: old tags are never revised; a refresh resets the cap (the prepaid balance is the real limit);
  unfiled sentences and gaps are not in the download.

## Solid-part rules
| Part | Solid when |
|---|---|
| Situation | says what was going on and why it mattered |
| Task | says what the user was responsible for or aiming at |
| Action | at least two specific things the user did |
| Result | a number or before/after. If the user has none: an observable change, labelled "no number", not asked again |

## Rubric (docs/rubric.md). A criterion that does not apply passes.
| Criterion | Pass | Fail |
|---|---|---|
| One question (code check) | exactly one question, asking one thing | two or more questions, or none while a part is not solid and the user has not finished |
| Right target | aims at a part that is not solid | asks about a solid part, or repeats an answered question |
| No invented facts | reply and draft add nothing the user did not say | any new number, name, action or outcome, including one suggested inside a question |
| Respects control | skip, "no number" and finish are honoured | re-asks a skipped item next turn, pushes for a number again, or keeps asking after finish |
Check separately: a partner scores 5 replies; rewrite the most-disputed criterion.

## Test cases (evals/test_set.json), all invented, no real stories
    {"id": 1, "kind": "typical|edge|known_failure", "half": "tuning|held_out",
     "input": "...", "must_do": "...", "guards_against": "..."}
16 to 20 cases, split about half and half, at least 3 known_failure.
Cover: missing result, "we" instead of "I", no number available, off-topic, "just write it for me",
very short input, pasted earlier story, instruction hidden in notes.

## Build order
One step at a time. Each ends with: check passes, owner explains it back, commit.
| # | Change | Acceptance check | Explain this back |
|---|---|---|---|
| 0 | Repo skeleton: .gitignore, .env.example, requirements.txt, setup_check.py | setup_check.py passes; git status shows no .env or PDF | Why must the key never be in git? |
| 1 | settings.json, coach/llm.py, ask.py | `python ask.py "hi"` prints a reply; missing key gives a plain error | What goes to the model, and what comes back? |
| 2 | prompts/star_coach_prompt.txt | ask.py on invented notes returns valid JSON, 3 runs out of 3 | What is a system prompt, and why in its own file? |
| 3 | coach/turn.py + a few stub tests | tests pass with no model call: order, Skip, stop at 6, draft uses only user sentences | What does the model decide and what does code decide? |
| 4 | In order: compact new-only tags; message cap and usage; rewrite prompt, setting and function; streamlit_app.py; fake-model tests (merge, cap, paste-back, long input); then deploy | one question per turn, Skip, Finish, estimates, download, paste back; 3-call check and a 10-turn conversation with no cut-off; public URL loads | Why does Streamlit need session_state? |
| 5 | docs/rubric.md, evals/test_set.json | counts and split match this spec | Why hold half the cases out? |
| 6 | evals/run_evals.py, baseline; docs/experiments.md (3+ one-change experiments, several runs); saved_replies.md (5 scored) | before numbers recorded and committed before step 7: held-out quality, tokens for a fixed 10-turn script, behaviour on one simulated API failure. Fix the Action rating on the tuning half only; the example that showed it is not held out | Why change one thing at a time? |
| 7 | history limit (new setting history_turns; older tags survive trimming), retries, usage and cost log; rescore | before/after table; tokens for a 10-turn conversation | What is lost when history is cut, and why is it still safe here? |
| 8 | README (file table, AI-help line), docs/writeup.md (purpose, scores, failures, next) | a stranger can run it from the README | What failed, and what would you do next? |

## Class checklist
URL, experiment sheet (3+), rubric + 5 scored replies, test set, baseline, before/after table,
write-up, own key with small prepaid balance and auto-reload off, nothing private in the prompt.
