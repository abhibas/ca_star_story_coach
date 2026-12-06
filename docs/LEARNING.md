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
