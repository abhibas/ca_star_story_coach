# Setup: git, GitHub, deploy
Repo folder: /Users/abhinabbasnyat/Files_Backup/CodeAcademy/ca_star_story_coach
Engineer does (step 0): git init -b main; add remote https://github.com/abhibas/ca_star_story_coach.git; skeleton; first commit.

You do:
1. Check identity: `git config --global user.name` and `git config --global user.email`.
   If empty, set them (GitHub's noreply email keeps yours private: GitHub > Settings > Emails).
2. GitHub login, once: `gh auth login` (GitHub.com, HTTPS, browser). No gh? `brew install gh`.
3. Create .env: `cp .env.example .env`, then add your key in an editor. Never paste it into a chat.
4. First push, after reviewing the commit:
   `cd /Users/abhinabbasnyat/Files_Backup/CodeAcademy/ca_star_story_coach`
   `git log --stat`   (no .env, no PDF)
   `git push -u origin main`
5. Deploy (step 4): share.streamlit.io > Create app > this repo, branch main, streamlit_app.py.
   Add LLM_API_KEY, LLM_BASE_URL, LLM_MODEL under Advanced settings > Secrets.
