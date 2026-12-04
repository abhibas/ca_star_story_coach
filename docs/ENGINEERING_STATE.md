# Engineering state (newest first)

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
