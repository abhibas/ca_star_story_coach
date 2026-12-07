# Learning log
Concepts that carry across projects, each with an example from a real project.
Add an entry only after it has been built and explained back. Keep entries short.

## Entry format
### Concept name
- Plain words:
- Example (project, file):
- Trade-off:
- How it fails / how to check:
- Habit:
- Interview question (PM / AI engineer):
- My answer, in my own words:

## ca_star_story_coach

### Secrets stay out of git (step 0)
- Plain words: the key lives in an untracked `.env`; `.env.example` shows only the names.
- Example: `.gitignore`, `.env.example`, `setup_check.py`.
- Trade-off: safer, but every machine and host needs the values set by hand.
- How it fails / how to check: `.env` committed or a key pasted into the example. Check `git status` and `git log --stat` before pushing.
- Habit: write `.gitignore` before the first commit.
- Interview question (PM / AI engineer): How do you handle API keys, and what do you do if one leaks? (Revoke it first; deleting the file does not remove it from history.)
- My answer, in my own words: "Anyone can see a public repo, so you don't want environment variables and sensitive info in it. A deleted key would still exist in the old commits, so you'd better change the key so the old one is redundant."
- Sharper version: anyone, including automated scanners, could use a leaked key and spend my credit. Revoke it at the provider first, create a new one, update `.env` and the host's secrets, then check usage. Rewriting history is optional cleanup and never replaces revoking.

### A model call is stateless (step 1)
- Plain words: each call sends a model name, a list of messages and limits; back comes reply text, why it stopped and token counts, or an error. The model keeps nothing between calls.
- Example: `coach/llm.py` (`ask_model`), `ask.py`; "hi" cost 14 input and 10 output tokens.
- Trade-off: you control exactly what the model sees, but "memory" means resending history, which costs more tokens each turn.
- How it fails / how to check: expecting it to remember; check the messages list actually sent. Errors: bad key, rate limit, no connection, cut-off reply.
- Habit: keep the model call in one module, and look at what is sent and the token count.
- Interview question (PM / AI engineer): How does a chatbot remember a conversation, and what does that do to cost?
- My answer, in my own words: "Messages go to the model, along with settings, excluding .env. The chat completion comes back: model, message, tokens, or an error message if that is hit. It wouldn't remember, but because the entire prior chat is sent, the hi would be included each turn."
- Sharper version: the request carries messages, model name and reply limit; the API key from `.env` goes along to authenticate, not as something the model reads. A chat app remembers only because its code resends earlier messages. `ask.py` does not, so a second run never sees "hi". Resent history makes input tokens grow every turn, which is why it gets limited.

### The system prompt (step 2)
- Plain words: standing instructions sent along with each request: role, goal, limits and output format.
- Example: `prompts/star_coach_prompt.txt`. Without it, the same notes got long rewrite options with outcomes the user never said, cut off at 300 tokens (3 runs of 3).
- Trade-off: a strict prompt is easier to test but less flexible, and it adds input tokens to every call.
- How it fails / how to check: it guides but does not guarantee. Check output in code and with repeated runs.
- Habit: keep the prompt in its own file, change one thing at a time, put nothing private in it.
- Interview question (PM / AI engineer): What goes in a system prompt, and what should be enforced in code instead?
- My answer, in my own words: "The system prompt has the first instructions the agent reads before doing the actual work. It sets the framework, guardrails, limits, goal, anything to orient the agent as the user wants. This allows other chats or agents to follow the same baseline instructions. Its own file keeps it separate of concerns."
- Sharper version: the model reads it on every call, because the code sends it every time. Its guardrails are requests, so anything that must hold (limits, valid format, one question shown) is enforced or checked in code. A separate file lets the prompt be edited, versioned and tested without touching code.

### Judgement in the model, rules in code (step 3)
- Plain words: the model rates and words questions; code checks the reply's shape and applies fixed rules.
- Example: `coach/turn.py`, `tests/test_turn.py` (fake model).
- Trade-off: code is predictable and testable but cannot tell whether a judgement is right.
- How it fails / how to check: a well-formed but wrong rating passes code. Unit tests check the rules; a test set and rubric check the judgement. Repeat runs, since output varies.
- Habit: if the answer is yes/no and must always hold, put it in code and test it.
- Interview question (PM / AI engineer): What would you leave to the model, and what would you enforce in code? How do you test each?
- My answer, in my own words: "The model decides on judgement decisions within defined bounds. Code uses rules to check and validate, and answers more yes/no outcomes on the structure and process."
- Sharper version: add an example of each and name the gap: code confirms the rating is one of three words, not that it is correct.

### State across reruns (step 4)
- Plain words: Streamlit runs the whole script again on every interaction; `st.session_state` keeps one visitor's data between runs.
- Example: `streamlit_app.py` stores the coaching session and the chat.
- Trade-off: very simple to write, but lost on refresh, so the message cap resets too.
- How it fails / how to check: history or counts vanish after a click or refresh. Click through and refresh.
- Habit: decide what must survive, and for how long.
- Interview question (PM / AI engineer): Where does a chat app keep conversation state, and what happens when it is lost?
- My answer, in my own words: "Session state survives a rerun so it can build on the responses each time it cycles through, so user input improvement is captured."
- Sharper version: without it each rerun would start empty. It keeps the user's sentences, tags and counts; the model learns nothing, the code resends the sentences each call.

### Held-out test set (step 5)
- Plain words: write test cases before tuning; tune on one half, and score the other half to see whether changes generalise.
- Example: `evals/test_set.json` (18 invented cases, 9 and 9), `docs/rubric.md`.
- Trade-off: only half the cases guide improvements, and a small half gives a rough score.
- How it fails / how to check: held-out cases influence the prompt (overfitting). Change the prompt only for tuning failures.
- Habit: define "good" and set the held-out half aside before the first experiment.
- Interview question (PM / AI engineer): Why hold out test cases, and what makes a held-out score untrustworthy?
- My answer, in my own words: "We hold half out for later testing, set aside before we begin so it doesn't influence."
- Sharper version: ...so it doesn't influence my prompt changes; its score then estimates performance on inputs I did not tune for. Here the same assistant wrote the cases and helps tune, which weakens that.

### Keeping or dropping a prompt change (step 6, experiment C)
- Plain words: a change stays only if the evidence shows it helps. C fixed a rating (case 2 Result solid) but the pass rate did not move, so it was dropped and B stays.
- Trade-off: a longer prompt costs tokens every call and can add side effects; a small test set (one case for this rule) cannot show a rule's value.
- How it fails / how to check: a rule looks useless only because no test case exercises it. Add a labelled case from a real failure, rerun, and retry the rule.
- Habit: record negative results; keep the eval set alive (rerun on every change, add cases from real failures, refresh held-out over time).
- Interview question (PM / AI engineer): How often do you revisit evals, and what do you do when production shows a failure the test set missed?
- My answer, in my own words: "In step B the prompt quality improved enough that C added no direction; or our sample doesn't reflect cases where C is needed."
- Sharper version: partly. C's target (case 2 Result rating) had already been cleared by A (0/3 to 3/3), and the blocker was Action, which stayed "thin" in every version. Recheck that a failure still exists before testing a fix for it. The sample point is right: one case cannot gate the rule.

### API error codes and what to do about them (step 6, API failure test)
- Plain words: an HTTP status code is the provider's one-number answer. 2xx worked, 4xx means the request or account is wrong (usually do not retry), 5xx means the provider has a problem (retry with a wait). A connection error or timeout has no code at all: nothing answered.
| Code | Meaning | Retry? | Typical cause here |
|---|---|---|---|
| 200 | OK | no | normal reply (can still be empty or cut off) |
| 400 | bad request | no | wrong model name, bad parameter, too many tokens |
| 401 | not authenticated | no | missing, wrong or expired key |
| 402 | payment required (OpenRouter, from memory, not verified) | no | prepaid balance is empty |
| 403 | forbidden | no | key lacks access, or content blocked |
| 404 | not found | no | wrong LLM_BASE_URL or model name |
| 408 / timeout | request took too long | yes, once or twice | slow model or network |
| 413 / 422 | too large / cannot process | no | input too long or malformed |
| 429 | too many requests | yes, after waiting | rate limit or provider busy; one of the commonest |
| 500 | provider internal error | yes | their bug |
| 502 / 503 / 504 | bad gateway / unavailable / gateway timeout | yes, with a wait | provider or model down or overloaded; also common |
| none (connection error) | nothing answered | yes | no internet, wrong host, provider down |
- Common in practice: 401 (key), 429 (rate limit), 503 and 504 (overload), timeouts, and the "200 but empty or unreadable" case (our "about 1 in 14 unreadable replies").
- How our code treats them (coach/llm.py): connection error gets its own message; 429 gets "busy or rate limit"; any other status shows "provider returned error N" and points at setup_check.py; no choices gives "empty reply". No automatic retries yet (max_retries=0); step 7 adds them. Rule for step 7: retry only 429, 5xx, timeouts and connection errors, with a short wait; never retry 400, 401, 402, 403, 404.
- The test target 127.0.0.1:1 produces only the connection-error case. Other rows need a local fake server returning that code.
- How it fails / how to check: retrying a 401 or 402 wastes calls and can spend money; a 200 with bad JSON is a quality failure, not an API error.
- Interview question: Which API errors would you retry and which would you surface to the user, and why?

### Examples in the prompt (few-shot) and ground rules
- Plain words: a few-shot example shows the model a sample input and the answer you want. Use it when a rule in words keeps failing and the format or judgement is easier to show than to say (our case 2 Action rating is a candidate).
- Ground rules: examples must be invented, never real user data or a test case; never copy a held-out or tuning case (the score would then measure memory, not skill); use 2-3 varied examples, not one, so the model copies the idea, not the wording; keep the topics different from the test set; include a near-miss that should fail as well as one that passes; keep neutral language and no names, numbers or sensitive topics; keep them short, since they cost tokens every call and can pull replies toward the example's wording or topic.
- Trade-off: examples fix stubborn behaviour but bias and lengthen the prompt. Test with and without, change one thing, and check for side effects on the other cases.
- Interview question: when would you use examples instead of instructions, and how do you stop them leaking your test data?

### Hardening: retries, history trimming, usage (step 7)
- Plain words: hardening makes the app fail gracefully and stay affordable as it grows. Retry temporary errors, set a timeout, stop resending old text, and count tokens.
- Example: `coach/llm.py` (timeout, retries), `coach/turn.py` (`history_turns`, `usage_summary`), `evals/fake_provider.py`.
- Trade-off: retries hide small outages but make a real outage take up to about 93 s to report; trimming saves tokens but the model re-reads less.
- How it fails / how to check: a retry on a 401 wastes calls; trimming could shift ratings. Check with a fake provider (fails once, 429, hang) and an on/off comparison of the same script.
- Habit: record the "before" number first, change one thing, rerun the same test.
- Interview question (PM / AI engineer): How do you make an LLM feature robust, and how do you test failures you cannot cause on the real service?
- My answer, in my own words: "Step 7 is hardening: making sure the code scales and is robust. We evaluate it with known errors such as API failures, using a fake provider to test the response we should expect. It lets us fail gracefully and checks that our design and architecture changes meet the goal and are more sound."
- Sharper version: add what was measured, not just built: fails-once went from an error to a normal reply (2 requests), always-503 gives a friendly message after 3 requests, a hang times out in 93 s, and trimming flattened input per call near 905 tokens. Trimming is safe here because code keeps every sentence and tag, the model only tags new sentences, and the draft is built from the user's own words in code. Limit: failures are simulated, not the real vendor.
