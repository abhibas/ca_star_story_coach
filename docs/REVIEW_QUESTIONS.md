# Review file: questions and learning moments
The owner's own "I'm not clear on this" questions, with short answers. Append new ones; revisit later.

| Question | Short answer |
|---|---|
| If we score the held-out set for a baseline, don't we end up looking at it? | Yes. The rule is not "never see it" but "never let it shape changes": record marks, pick experiments only from tuning failures. Stronger setups have someone else hold and score it. |
| Is the baseline compared with the first tuning score? | No. Compare the same cases before and after. Held-out baseline pairs with held-out after; the tuning start pairs with each tuning experiment. |
| Who decides how many experiments, and which wins? | The engineer proposes, the owner decides. The class asks for at least three, one change each, several runs. Choose volume by what you can score carefully; pick the winner on tuning results. |
| What am I judging? | The question the coach showed (and the draft), against the four rubric criteria, using the rubric's solid-part rules rather than the model's own rating. |
| Why simulate an API failure? | To measure robustness on demand, before adding retries, so there is a before and after. |
| What is ten_turns? | A fixed, invented ten-message conversation plus Finish, used to compare token cost before and after. |
| Why use a fake model in unit tests? | It tests the code's rules for free and repeatably. Model quality is tested with real runs. |
| What does the model decide and what does code decide? | Model: ratings, tags, question wording. Code: format checks, order, skip, limits, draft. Code cannot tell whether a rating is right. |
| Is the 300-token cap an instruction or enforced? | Enforced: sent as max_tokens and the provider stops there. The model is not told. |
| Do we need the openai library? | It is a client for a request format many providers accept, including OpenRouter. |
| How is gh different from git? | git versions files and pushes; gh is GitHub's own command-line tool. Not needed here. |
| Is the simulated API failure required, or extra? | Required: the write-up needs a robustness number (does the app still answer when the API fails). |
| Could the API-failure test be confused with retry logic? | Yes. There is already one retry for unreadable replies; API retries come in step 7. A permanently unreachable address fails with or without retries, so also test a failure that happens once. |
| What does "fails once" mean for the API test? | A temporary failure: the first call fails, a second call would succeed. Without retries the user sees an error; with retries the app recovers. A provider that is down for good fails either way. |
| Why is the one-question score sometimes F with a fine prompt? | The code check marks an unreadable reply as F. That is a reliability problem, not wording. |

## Learning moments (from the learning cards)
| Concept | Trade-off | How it fails / how to check | Terms |
|---|---|---|---|
| Secrets in .env | safe, but set up per machine | key committed; check git status | .gitignore, remote |
| Virtual environment | isolated, more disk | wrong python; use .venv/bin/python | commit, push |
| Smoke test | quick, says nothing about quality | bad key or model name | base URL, model name |
| One module for the model call | one more file | key, rate limit, cut-off | token, max_tokens |
| Stateless calls | memory means resending history | input tokens grow each turn | context, finish reason |
| Small commits and revert | more ceremony | secrets slip in; list files | staging, revert |
| Structured output | testable, less free | broken or cut-off JSON | system prompt, scope |
| Prompt as a contract; format vs quality | cheap format checks cannot judge | valid but wrong reply | schema, known failure |
| Rules in code, judgement in model | code only as smart as its rules | wrong rating passes code | stub, unit test |
| Arrange, act, assert; fail first | covers only what it checks | test that cannot fail | assertion, syntax error |
| Session state and reset | lost on refresh | history or counts vanish | rerun, callback |
| Config outside code | two places to keep in step | missing secret on host | deploy, build log |
| Rubric evaluation | repeatable, loses nuance | scorers read it differently | held-out, inter-rater agreement |
| Measure before changing; one change at a time | slower | noise looks like progress | baseline, pass rate |
| Targeted fix, side effects | fixing one case can break another | rerun the whole tuning half | regression, overfitting |
| Data leakage | stricter handling of held-out | held-out shapes changes | leakage, partner scoring |
