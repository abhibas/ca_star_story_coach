# Engineering state (newest first)

## 2026-12-04: Step 2, real 3-run check
- Done: owner ran ask.py three times on invented notes with the prompt.
- Verified: terminal read; JSON transcribed and checked: valid shape in 3 of 3; no code fences; no cut-off; no invented facts seen on reading. Tokens in/out: 611/151, 611/147, 611/242.
- Not verified: any other input; commit pending owner's yes.
- Surprises (not fixed): (1) action rated thin in 3 of 3 although the notes give two specific actions, so by the spec's rule it should be solid; (2) run 3 asked "Why was the report being late?", awkward and aimed at cause, not why it mattered; (3) run 3 pretty-printed the JSON and used 242 of 300 tokens on only four sentences, so longer notes risk cut-off. Candidates for test cases and step 6 experiments.

## 2026-12-04: Step 2, system prompt
- Done: prompts/star_coach_prompt.txt; missing prompt file is now a plain error; docs/ROADMAP.md; CLAUDE.md v0.3; brief, learning entry and status updated. One question per turn kept.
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
- Done: git init (main), origin added; .env.example, requirements.txt, setup_check.py (adapted from the class repo); .venv with requirements; CLAUDE.md v0.2; docs/PROJECT_PLAN.md and docs/LEARNING.md. Nothing committed or pushed.
- Verified: requirements installed and import (openai 3.63.0, streamlit 1.68.0); setup_check.py compiles; PDF shows as ignored.
- Not verified: setup_check.py run (owner, needs key); model name still valid; push access to origin.
- Surprises: gh is not installed; CLAUDE.md already existed; the handout has requirements the spec does not cover (PROJECT_PLAN gaps).
