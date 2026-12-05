"""Tests for the turn loop, using a fake model: no key, no network, no cost.

Run from the project folder:
    .venv/bin/python -m unittest discover -s tests -v
"""

import json
import unittest

from coach import turn


def reply(ratings="missing", tags=(), asking=turn.PARTS):
    parts = {p: ratings for p in turn.PARTS} if isinstance(ratings, str) else ratings
    return json.dumps({
        "parts": parts,
        "sentences": [{"id": i, "part": p} for i, p in tags],
        "questions": [{"part": p, "question": f"About {p}?"} for p in asking],
    })


def fake(*replies):
    """A stand-in for the model that returns the given replies in turn (the last one repeats)."""
    waiting = list(replies)

    def ask(messages):
        ask.calls.append(messages)
        return {"reply": waiting.pop(0) if len(waiting) > 1 else waiting[0]}

    ask.calls = []
    return ask


class TurnTests(unittest.TestCase):

    def setUp(self):
        self.state = turn.new_session()

    def test_question_order(self):
        turn.add_user_text(self.state, "Something happened.", fake(reply()))
        self.assertEqual(turn.queue(self.state), ["result", "action", "situation", "task"])
        self.assertEqual(self.state["current"]["part"], "result")

    def test_skip_goes_to_back_and_is_not_asked_next_turn(self):
        model = fake(reply())
        turn.add_user_text(self.state, "Something happened.", model)
        turn.skip(self.state)
        self.assertEqual(self.state["current"]["part"], "action")
        self.assertEqual(turn.queue(self.state)[-1], "result")
        turn.add_user_text(self.state, "More.", model)
        self.assertEqual(self.state["current"]["part"], "action")

    def test_suggests_stop_at_six_questions(self):
        model = fake(reply())
        for count in range(1, 7):
            turn.add_user_text(self.state, "More.", model)
            self.assertEqual(turn.should_suggest_stop(self.state), count >= 6)
        turn.add_user_text(self.state, "Still going.", model)
        self.assertIsNotNone(self.state["current"])  # the user may continue

    def test_draft_uses_only_user_sentences(self):
        text = "Reports were late. I made a checklist.\nThey arrived on time."
        tags = [(1, "situation"), (2, "action"), (3, "result")]
        turn.add_user_text(self.state, text, fake(reply("solid", tags, asking=[])))
        self.assertEqual(
            turn.build_draft(self.state),
            "Situation:\nReports were late.\n\nTask:\n(nothing yet)\n\n"
            "Action:\nI made a checklist.\n\nResult (no number):\nThey arrived on time."
        )

    def test_solid_part_is_not_asked(self):
        ratings = {"situation": "thin", "task": "thin", "action": "thin", "result": "solid"}
        turn.add_user_text(self.state, "Something happened.", fake(reply(ratings)))
        self.assertEqual(self.state["current"]["part"], "action")

    def test_bad_json_twice_keeps_the_text(self):
        model = fake("not json")
        self.assertEqual(turn.add_user_text(self.state, "Keep me.", model), turn.BAD_REPLY)
        self.assertEqual(len(model.calls), 2)
        self.assertEqual(self.state["sentences"][0]["text"], "Keep me.")


if __name__ == "__main__":
    unittest.main()
