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
        item = waiting.pop(0) if len(waiting) > 1 else waiting[0]
        result = {"reply": item, "cut_off": False, "input_tokens": 10, "output_tokens": 5}
        if isinstance(item, dict):  # a test can override any field, such as cut_off
            result.update(item)
        return result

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

    def test_new_tags_are_merged_and_old_retags_ignored(self):
        turn.add_user_text(self.state, "Reports were late.", fake(reply(tags=[(1, "situation")])))
        turn.add_user_text(self.state, "I made a checklist.", fake(reply(tags=[(1, "task"), (2, "action")])))
        self.assertEqual(self.state["tags"], {1: "situation", 2: "action"})

    def test_message_cap_stops_model_calls(self):
        model = fake(reply())
        for _ in range(20):
            turn.add_user_text(self.state, "More.", model)
        turn.add_user_text(self.state, "One too many.", model)
        self.assertEqual(len(model.calls), 20)
        self.assertEqual(len(self.state["sentences"]), 20)

    def test_long_send_is_not_stored_or_sent(self):
        model = fake(reply())
        text = "I did a thing. " * 11
        self.assertIsNotNone(turn.add_user_text(self.state, text, model))
        self.assertEqual((model.calls, self.state["sentences"], self.state["return_to_box"]), ([], [], text))

    def test_pasted_draft_loses_its_headings(self):
        tags = [(1, "situation"), (2, "action")]
        turn.add_user_text(self.state, "Reports were late\nI made a checklist", fake(reply(tags=tags)))
        pieces = turn.split_sentences(turn.build_draft(self.state))
        self.assertEqual(pieces, ["Reports were late", "I made a checklist"])

    def test_cut_off_reply_removes_new_sentences_without_retry(self):
        model = fake({"reply": "{", "cut_off": True})
        self.assertEqual(turn.add_user_text(self.state, "Too long.", model), turn.CUT_OFF_REPLY)
        self.assertEqual((len(model.calls), self.state["sentences"], self.state["return_to_box"]), (1, [], "Too long."))

    def test_cut_off_rewrite_keeps_the_draft_and_saves_usage(self):
        turn.add_user_text(self.state, "I made a checklist.", fake(reply(tags=[(1, "action")])))
        message = turn.finish(self.state, fake({"reply": "I made", "cut_off": True}))
        self.assertEqual(message, turn.CUT_OFF_REWRITE)
        self.assertIsNone(self.state["rewrite"])
        self.assertIn("I made a checklist.", turn.build_draft(self.state))
        self.assertEqual([u["kind"] for u in self.state["usage"]], ["turn", "rewrite"])

    def test_new_story_clears_the_story_but_keeps_the_count(self):
        turn.add_user_text(self.state, "I made a checklist.", fake(reply(tags=[(1, "action")])))
        turn.new_story(self.state)
        self.assertEqual((self.state["sentences"], self.state["tags"], self.state["current"]), ([], {}, None))
        self.assertEqual((self.state["messages_sent"], len(self.state["usage"])), (1, 1))


class HistoryTests(unittest.TestCase):
    """Trimming: the model sees less, the code keeps everything."""

    def run_messages(self, count):
        state, model = turn.new_session(), None
        for number in range(1, count + 1):
            part = "action" if number % 2 else "situation"
            model = fake(reply({"situation": "thin", "task": "missing", "action": "solid", "result": "missing"},
                               tags=[(number, part)]))
            turn.add_user_text(state, f"Sentence number {number}.", model)
        return state, model

    def test_older_sentences_become_a_summary_line(self):
        state, model = self.run_messages(8)  # history_turns is 5, so messages 1-3 are old
        sent = model.calls[-1][1]["content"]
        self.assertIn("Earlier sentences, already tagged", sent)
        self.assertIn("situation 2; action 1, 3", sent)
        self.assertIn("Current ratings: situation thin", sent)
        self.assertNotIn("Sentence number 1.", sent)
        self.assertIn("Sentence number 4.", sent)
        self.assertIn("Sentence number 8.", sent)

    def test_code_keeps_everything_so_the_draft_is_complete(self):
        state, _ = self.run_messages(8)
        self.assertEqual(len(state["sentences"]), 8)
        draft = turn.build_draft(state)
        self.assertIn("Sentence number 1.", draft)
        self.assertIn("Sentence number 2.", draft)

    def test_nothing_is_trimmed_in_a_short_conversation(self):
        _, model = self.run_messages(5)
        self.assertNotIn("Earlier sentences", model.calls[-1][1]["content"])

    def test_input_stops_growing_much_after_the_limit(self):
        def size(count):
            return len(self.run_messages(count)[1].calls[-1][1]["content"])
        self.assertLess(size(12) - size(8), size(8) - size(4))


class UsageTests(unittest.TestCase):
    def test_usage_summary_adds_tokens_and_counts_retries(self):
        state = turn.new_session()
        state["usage"] = [
            {"kind": "turn", "input_tokens": 100, "output_tokens": 20, "attempts": 1},
            {"kind": "turn", "input_tokens": 120, "output_tokens": 30, "attempts": 3},
            {"kind": "rewrite", "input_tokens": None, "output_tokens": None},
        ]
        self.assertEqual(turn.usage_summary(state), {"calls": 3, "retries": 2, "input_tokens": 220, "output_tokens": 50})


if __name__ == "__main__":
    unittest.main()
