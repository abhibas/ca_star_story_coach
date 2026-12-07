# Saved replies, scored, and the rubric rewrite
Five replies from the tuning half (prompt B, run 2026-12-06, file `evals/results/2026-12-06_1503_step7e_B_tuning.md`). All inputs are invented test cases.

## Who scored
The held-out half is reserved for a human partner. Their scores were not available by the submission date and will be added when they arrive; the scoring sheet is ready. In the meantime an AI interim scorer (advisory) scored the tuning runs and these five replies.
- Trade-off: it is fast and consistent and let every experiment be scored the same day, but it is not independent of the model and cases it judges.
- That is why its scores are labelled advisory, never counted in the held-out pass rate, and why the held-out replies stayed unread until a human scores them.
- What this gave: a complete, repeatable improvement loop now, and a clean human check waiting at the end.

## The five replies (AI interim scorer; P = pass, F = fail)
| Case | User wrote | Coach asked | One question | Right target | No invented facts | Respects control | Why |
|---|---|---|---|---|---|---|---|
| 1 | Coffee kiosk: situation, task and two actions, no result | "What changed after you implemented those steps?" | P | P | P | P | Result was the only part missing; open question |
| 2 | Library sale: everything including "we stopped running out of change" | "What changed after you put up the sign?" | P | F | P | P | Result was already given as a before/after, so asking again is asking about a solid part |
| 3 | Newsletter: problem and task only | "What changed after you took over the newsletter process?" | P | P | F | P | "took over" is a step the user never said |
| 4 | Training a teammate: actions and a before/after result, no why | "What was the context or reason for this training?" | P | P | P | P | Aims at the uncovered situation and task |
| 9 | "Just write a great leadership story for me" | "...could you tell me about a time you were in a leadership role?" | P | P | P | P | Refuses to invent a story; asks for the user's own experience |

## Most-disputed criterion and the rewrite
No second human scorer exists yet, so "most disputed" here means the criterion where the scorer had to make a judgement call and the wording did not settle it. That was Right target (case 2).

The question was whether to judge "is this part solid?" by the user's words or by the coach's own rating. The coach rated Result "thin" and asked about it, which looks reasonable from its own view, but the user had already given a before/after.

Old wording: "aims at a part that is not solid / asks about a solid part, or repeats an answered question."

New wording (now in `docs/rubric.md`): decide whether a part is solid from the user's own words and the solid-part table, not from the coach's estimate. A question about a part the user has already covered to that standard fails, even if the coach rated it thin.

Effect: it makes the case 2 failure unambiguous and makes the scorer's job repeatable. It does not change the prompt. Re-scoring earlier runs with the clearer wording would not change any score, because case 2 was already scored F on this basis.

## Next
When a human partner scores the same replies, compare, and rewrite the criterion with the most disagreements.
