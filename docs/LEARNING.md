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
