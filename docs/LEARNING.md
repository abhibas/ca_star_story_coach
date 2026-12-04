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
