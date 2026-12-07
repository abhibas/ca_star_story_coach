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

| Why did C change a rating but not the score? (owner answer: B was already enough, or the sample is not reflective) | Half right. B did not fix case 2: it still failed. C fixed the Result rating, but the failure moved to Action, which stayed "thin". The sample point is also right: only one case tests this rule, so 3 runs cannot show C's value. Decision: keep B, drop C. |
| How does the API-failure test tell a failure from a retry? | The current test cannot. It uses an address that never answers, so it fails with or without retries; it only shows the app fails gracefully (message, text kept). To see retries you need "fails once": call 1 fails, call 2 succeeds. Before step 7: user sees an error. After: user sees a normal reply. Same test, different result, so the difference is the retry. |
| Should each rubric dimension get its own edge case (e.g. respects control by asking it not to)? | Yes. Make each criterion one that can fail: a user who says skip, "no number", finish, or "stop asking". Today single-message cases barely test control (27/27 always), so a pass there means little. Multi-turn cases are needed; unit tests cover Skip and Finish in code. |
| Can we add test cases after the held-out split? Or restart? | Adding is fine if the new cases are assigned to a half before anyone tunes on them, and the held-out half is never used for tuning. Do not move a case between halves after seeing results. Best practice: write a larger pool, split it, then add cases as failures appear in real use, labelled with the date. Report old-set and new-set scores separately so scores stay comparable. |
| How often should evaluation be revisited? | Not once. Rerun the fixed set on every prompt, model or settings change (regression check); add cases from real user failures continuously; refresh the held-out set periodically because it gets stale once used; re-check human scoring now and then. Industry: an eval set is a living regression suite plus production monitoring (sampled logs, thumbs, failure reports), not a one-time exam. |
| PM interview lens on evals | Say: what is the rubric measuring and why, how do you know the scorer is reliable, how do failures in production flow back into the test set, what is the release gate (e.g. no drop on any criterion), and what is the cost. Name limits: small sample, AI scorer, noise of 1-2 runs. |
| If a before/after failure appears later, did the rubric fail? | No, the rubric did its job if it catches it. What was missing was a case: our set had one before/after case, so it could not gate the rule. The fix is a new labelled case (from the real failure), then rerun; then retry C. A rubric fails when it passes a bad reply (e.g. scorers disagree). A test set fails when it does not contain the situation. |
| Is staying with B right? | Yes. No gain means no justification for more prompt text: longer prompts cost tokens on every call and can add side effects. Keep the change only if evidence supports it. C stays recorded in experiments.md as tried and not kept (a negative result counts for the assignment). |

## PM interview practice (read aloud, answer in 60-90 seconds)
Answer shape: what it measures, how you know it is reliable, what the gate is, what the limits are.
| Question | Strong answer outline |
|---|---|
| How do you know your AI feature is good? | A rubric with 3-5 criteria that each can fail; a test set of typical, edge and known-failure cases; a baseline before any change; pass rate per criterion, not one score. Human partner scores the held-out half; AI scoring is advisory. |
| Why hold out test cases? | To estimate how it behaves on inputs I did not tune for. If I tune on a case, its score stops being evidence. |
| How often do you rerun evals? | On every prompt, model or settings change (regression); continuously add cases from real failures; refresh the held-out set periodically because looking at it uses it up; recheck human scoring now and then. |
| A user reports a failure. What do you do? | Fix it, and also add the ticket as a labelled test case so it cannot silently return; rerun the whole set to catch side effects (our action rule fixed one case and broke another). |
| One ticket, five, or fifty: tune or hold out? | One or two: tune on all, since you have already read them and a held-out of one is an anecdote; they become permanent regression cases. Around fifty: split, keeping a fresh held-out (about 10-20) stratified by failure type. |
| Can you reuse the held-out set? | As a pass/fail gate, yes. But every time it influences a decision it leaks into the prompt, so refresh it with new real cases when the prompt has changed a lot or the replies have been read. |
| An experiment did not help. What now? | Drop it, record it as a negative result, and check whether its target failure still existed (ours had already been cleared). More prompt text costs tokens on every call and can add side effects. |
| What would a before/after failure later mean? | Not that the rubric failed: the test set had no case for it. Add the case, rerun, retry the rule. A rubric fails when it passes a bad reply or scorers disagree. |
| How do you test API failure? | Two kinds: never answers, and fails once. Without retries both show an error; with retries only "fails once" recovers. Use a local fake server to fail on command; the real vendor cannot be made to fail. |
| What are the limits of your evals? | Small sample (27 runs, noise of 1-2), invented cases, AI scorer on the tuning half, one model, one rubric. |

### More Q&A from the owner (2026-12-06)
| Question | Answer |
|---|---|
| Why did C add no value? | Its target (Result rating in case 2) had already been cleared by A. Action stayed "thin" in every version, so every version after v1 asks about Action and fails. See docs/experiments.md. |
| Did the API test cover real vendor failures? | No. It points at an address nothing listens on (connection error only). The code also handles 429, other status errors and empty replies; those need a local fake server that returns them on command, plus a "fails once" mode. |
| Tickets: tune, hold out, or both? | See the interview table. Tune on tickets; every fix becomes a regression case; keep the old held-out as the gate; add a fresh held-out when there are enough new cases. |
| Why did we not try to improve Action in C? Must this be decided beforehand? | A already targeted Action (solid with two actions: 1/12 to 8/12) but case 2 stayed thin. C was picked from the list written after v1, which was stale by then. Better practice: after each experiment, recount the remaining failures and pick the largest one (frequency times severity). After B the largest remaining right-target failure was case 2 Action (3 runs). So D should have been Action on case 2. Decide the process beforehand (rank by failure tally, recheck after each change), not the experiments. |
| Where are the error codes? | docs/process/LEARNING.md, section "API error codes and what to do about them". |
| Held-out final run on B | Run 2026-12-06 (label finalB), partner sheet evals/results/finalB_scoresheet.html. Engineer did not open the replies. |
| How long do you keep running experiments? When to test on held-out? | Until the next change adds nothing, or cost and time say stop. Tune on the tuning half after each change; run held-out once on the final prompt (checking it each time makes it part of tuning). |
| With 50 tickets, what if held-out shows issues the tuning part did not? | Review all first and group by failure type, split inside each group so held-out has every type. A type found only in held-out is a real gap: add it to tuning, refresh held-out. |
| What happened with D? | Targeted case 2 Action. Did not move it (0/3 in all five versions) and made case 1 worse. Not kept. Wording alone does not fix a noisy rating on this model; logged as known limit. |
| When to bake examples into the prompt? | See the section in docs/process/LEARNING.md "Examples in the prompt". |

| What does an AI scoring an AI against an AI-written rubric tell us? Is that what agentic AI does? | It gives fast, consistent, cheap triage and found real, repeatable failures (case 2 and case 3 recur across runs). It is not ground truth: the same family of model, and here the same engineer, wrote the cases, the rubric and the scores, so errors can be correlated and blind spots shared. The pattern is "LLM as judge" and is common in industry, usually calibrated against human labels (agreement rate) on a sample. In agentic systems the same shape appears: the model proposes, code constrains, and a human or a check gates anything irreversible. Here: the model rates and asks, code validates and builds the draft, a human partner scores the held-out half. |
| What do we say about the missing human partner scores? | They were not available before submission. An interim AI scorer (advisory) kept iteration moving. Trade-off: fast and consistent, but not independent. The held-out sheet is ready to be scored and added. |
| Where is the raw data after trimming? | In the session only: code keeps every sentence and tag in session state, and the draft is built from them. Nothing is stored after the session ends; the download is the draft. The eval runs save their invented test inputs and replies in evals/results/. Trimming only changes what is resent to the model. What the provider logs is outside this project (check the provider's policy). |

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
| Eval as a living suite | more upkeep, catches regressions | set goes stale; add cases from real failures | regression suite, drift |
| Test set coverage vs rubric | rubric needs cases that can trip it | rule untested because no case exercises it | gate, coverage |
| Keep only changes that help | simpler prompt, less cost | extra text adds side effects | negative result, prompt bloat |
