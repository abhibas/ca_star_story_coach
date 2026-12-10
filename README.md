# STAR Story Coach

A small chat app that helps you turn your own experience into one STAR story (Situation, Task, Action, Result), one question at a time. It never writes the story for you: the draft is built from your own sentences, and the coach only decides which part is weakest and asks one open question about it.

Live app: https://dmzrkhc9obsbcchuw4hiq4.streamlit.app/

Built from a written spec ([build/star_coach/SPEC.md](build/star_coach/SPEC.md)) with a step-by-step build order, so each change had an acceptance check before it was committed.

Built as a class project (Code Academy, Project 1) and kept as a portfolio piece. Read next: [writeup.md](writeup.md) (results, failures, next steps) and [APPROACH.md](APPROACH.md) (how the work was organised and evaluated).

## How it works
1. You type a few sentences about something you did.
2. The model reads them and returns small JSON: a rating (missing, thin, solid) for each STAR part, which part each new sentence belongs to, and one candidate question per weak part.
3. Plain code does the rest: numbers your sentences, merges tags, builds the draft from your exact words, picks the next question, handles Skip, Finish, message limits, retries and history trimming.
4. At Finish, a second prompt makes one short polished rewrite using only your facts. You can download the draft and paste it back later.

The model decides ratings and question wording. Code decides format checks, order, limits and the draft. The ratings are shown as "coach's estimate" because they can be wrong.

## How I used AI
I worked as the product manager of a small AI team: a PM agent helped me turn goals into the spec, roadmap, handoffs and learning log, and an engineer agent (Claude Code) built the app one step at a time against that spec. My role was the human in the loop at every step:
- **Direction and rules.** I set the scope, the engineer's working rules (`CLAUDE.md`) and the order of work, and reviewed the spec and rubric before any code depended on them.
- **Gates.** I approved every plan, commit and push, and nothing moved on until the step's acceptance check passed and I had answered an "explain this back" question in my own words.
- **Judgement calls.** I decided what to keep and what to drop (kept prompt B; dropped experiments C and D, which did not help), what counts as advisory versus real evidence, tokens-only cost tracking, and which claims are safe to publish.
- **Challenge.** I questioned results and plans, and that changed the work: it led to experiment D, the post-trimming test, the fake provider for failure testing, and corrections to the engineer agent's analysis.
- **Integrity rules.** Held-out replies stay unread by the engineer, no keys or personal data in the repo, and AI-written test cases and AI scores are labelled as such.

## Where AI and agents are used
| Layer | Role of AI | Autonomy |
|---|---|---|
| The coach | The model rates the four parts and proposes one question; code validates, merges, builds the draft and enforces limits | Low: a guided workflow, no tools, no multi-step planning |
| The build | PM agent for spec and roadmap; engineer agent writes code and runs tests and evals inside one step | Medium: acts within a step, then stops for my approval |
| The evaluation | An AI interim scorer scores tuning runs against the rubric | Advisory only; a human partner scores the held-out half |
The pattern: the model proposes, code constrains, a human gates anything that matters. I kept autonomy low where the cost of an invented fact is highest.

## How I evaluate AI work
1. Define "good" first: four pass/fail criteria, each with a fail description (`docs/rubric.md`).
2. Build a test set of typical, edge and known-failure cases, and set half aside as held-out before tuning.
3. Record a baseline, then change one thing at a time and rerun the same cases several times, because single runs are noisy.
4. Look at examples, not just totals: what slipped through, the fix, and the word-level prompt diff (`docs/process/experiment_walkthrough.md`).
5. Keep negative results, and re-check that a failure still exists before spending a run on it.
6. Test failures you cannot cause on a real service with a fake provider, and check that a change such as history trimming does not alter behaviour beyond run-to-run variation.
7. Label who scored what: AI scores are advisory; human scores count.
Results: [writeup.md](writeup.md) and [docs/experiments.md](docs/experiments.md).

## Run it yourself
You need Python 3.13 and an API key for any provider that accepts the OpenAI-style chat API (for example OpenRouter).
```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example .env        # then add your own key; never commit .env
.venv/bin/python setup_check.py
.venv/bin/streamlit run streamlit_app.py
```
Ask the model once from the command line: `.venv/bin/python ask.py "hi"`.

## Tests and evaluation
```bash
.venv/bin/python -m unittest discover -s tests -v                 # no key needed
.venv/bin/python evals/run_evals.py cases tuning --runs 3 --label try1   # real model
.venv/bin/python evals/run_evals.py score evals/results/<file>.md
.venv/bin/python evals/run_evals.py ten_turns --label try1
.venv/bin/python evals/run_evals.py api_failure --label try1      # uses evals/fake_provider.py
.venv/bin/python evals/run_evals.py trim_check --label try1 --runs 3
```
Results are saved in `evals/results/`. All test cases are invented; there are no real stories in this repo.

## Files
Laid out as the class spec describes. Extra material is kept under `docs/process/`.
| Path | What it is |
|---|---|
| writeup.md | one-page write-up: purpose, scores, failures, next steps |
| APPROACH.md | how the class tasks were met, the working method, and how AI work was evaluated |
| streamlit_app.py | the screen only |
| coach/llm.py | the one place that calls the model: timeout, retries, usage |
| coach/turn.py | the turn loop: tags, queue, Skip, stop, draft, history trimming |
| prompts/ | the coach prompt (final version B) and the rewrite prompt |
| settings.json | limits: reply tokens, messages, sentences, history turns |
| ask.py, setup_check.py | ask the model once; check the setup |
| evals/test_set.json, evals/run_evals.py | 18 invented cases (9 tuning, 9 held out) and the runner |
| evals/fake_provider.py, evals/results/ | a fake provider for failure tests; saved run results |
| tests/ | unit tests with a fake model and a fake provider |
| docs/rubric.md | the four pass/fail criteria |
| docs/experiments.md | four prompt experiments, scores and the step 7 before/after |
| docs/saved_replies.md | five scored replies and the rubric rewrite |
| build/star_coach/SPEC.md | the spec the app was built against |
| docs/process/ | learning notes, interview practice, working log, plan, roadmap |

## Limits
Session-only: nothing is stored, and a refresh resets the message cap. Part ratings can be wrong (see the write-up). Failure tests use a fake provider, not the real vendor. Human partner scores of the held-out half are pending (sheet ready).
