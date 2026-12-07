# Three-minute talk notes
1. The problem (20 s): people have real experience but struggle to turn it into a clear STAR story; a chatbot that writes it for them invents facts.
2. The design (40 s): the model rates the four parts and asks one question; plain code builds the draft from the user's own sentences. Model decides judgement, code decides rules.
3. How I knew if it was good (60 s): a four-criterion rubric, 18 invented cases split into tuning and held-out halves, a baseline, then four one-change prompt experiments. Two helped; two did not and are kept as results. Best prompt went from 18/27 to 22/27 on tuning (advisory AI scores).
4. Hardening (30 s): retries, a timeout, history trimming and a token counter; tested with a fake provider that fails once, rate-limits or hangs.
5. What failed and what next (30 s): the Action rating on one case never moved in any prompt version; next: a code-side count or an example in the prompt. Human partner scores of the held-out half to be added.
6. How I worked (optional): I acted as PM of a small AI team (PM agent and engineer agent), one step at a time, explain-back at every step (APPROACH.md).
