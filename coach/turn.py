"""The turn loop. The model judges the story; this code applies the rules.

Not run directly. Test it from the project folder:
    .venv/bin/python -m unittest discover -s tests -v
"""

import json
import re

from coach.llm import LLMError, ask_model, load_settings, load_system_prompt

PARTS = ("situation", "task", "action", "result")
RATINGS = ("missing", "thin", "solid")
ASK_ORDER = ("result", "action", "situation", "task")
STOP_AFTER = 6
BAD_REPLY = "Sorry, I couldn't read the coach's reply. Your text is saved. Add more, or try again."


def new_session():
    return {
        "sentences": [],   # {"id", "text", "asked"}: the user's own words and the question they answered
        "parts": {part: "missing" for part in PARTS},
        "tags": {},        # sentence id -> part
        "candidates": {},  # part -> the model's question for it
        "current": None,   # {"part", "question"} being shown
        "skipped": [],     # skipped parts, oldest first; they go to the back of the queue
        "on_hold": set(),  # skipped since the last turn; not asked on the next one
        "asked": 0,        # questions shown, including skipped ones
    }


def split_sentences(text):
    pieces = re.split(r"(?<=[.!?])\s+|\n+", text)
    return [piece.strip() for piece in pieces if piece.strip()]


def model_input(state):
    lines, last_asked = [], None
    for sentence in state["sentences"]:
        if sentence["asked"] and sentence["asked"] != last_asked:
            lines.append(f"Asked: {sentence['asked']}")
        last_asked = sentence["asked"]
        lines.append(f"[{sentence['id']}] {sentence['text']}")
    return "\n".join(lines)


def parse_reply(reply, known_ids):
    """Return the model's data if it has the right shape, otherwise raise ValueError."""
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", reply.strip())
    data = json.loads(text)  # a JSON error is a kind of ValueError
    try:
        parts = {part: data["parts"][part] for part in PARTS}
        if any(rating not in RATINGS for rating in parts.values()):
            raise ValueError("unknown rating")
        tags = {}
        for item in data["sentences"]:
            if item["id"] not in known_ids or item["part"] not in PARTS:
                raise ValueError("unknown sentence id or part")
            tags[item["id"]] = item["part"]
        candidates = {}
        for item in data["questions"]:
            part, question = item["part"], item["question"].strip()
            if part not in PARTS or not question:
                raise ValueError("bad question")
            if parts[part] != "solid":
                candidates.setdefault(part, question)  # at most one per part
    except (KeyError, TypeError, AttributeError):
        raise ValueError("wrong shape")
    return {"parts": parts, "tags": tags, "candidates": candidates}


def queue(state):
    """Parts that have a question, in the order they should be asked."""
    fresh = [p for p in ASK_ORDER if p not in state["skipped"]]
    return [p for p in fresh + state["skipped"] if p in state["candidates"]]


def show_next(state):
    waiting = [p for p in queue(state) if p not in state["on_hold"]]
    if not waiting:
        state["current"] = None
        return
    state["current"] = {"part": waiting[0], "question": state["candidates"][waiting[0]]}
    state["asked"] += 1


def add_user_text(state, text, ask=ask_model):
    """Store the user's text, ask the model, pick the next question. Return an error message or None."""
    asked = state["current"]["question"] if state["current"] else None
    for piece in split_sentences(text):
        state["sentences"].append({"id": len(state["sentences"]) + 1, "text": piece, "asked": asked})
    if not state["sentences"]:
        return "Type something about your experience first."

    known_ids = {sentence["id"] for sentence in state["sentences"]}
    try:
        messages = [
            {"role": "system", "content": load_system_prompt(load_settings())},
            {"role": "user", "content": model_input(state)},
        ]
        for attempt in range(2):  # the first try and one retry for bad JSON
            try:
                data = parse_reply(ask(messages)["reply"], known_ids)
                break
            except ValueError:
                if attempt == 1:
                    return BAD_REPLY
    except LLMError as error:
        return f"{error} Your text is saved."

    state.update(data)
    show_next(state)
    state["on_hold"] = set()
    return None


def skip(state):
    if not state["current"]:
        return
    part = state["current"]["part"]
    if part in state["skipped"]:
        state["skipped"].remove(part)
    state["skipped"].append(part)
    state["on_hold"].add(part)
    show_next(state)


def should_suggest_stop(state):
    """A suggestion only: the user may keep going, and Finish is always available."""
    all_solid = all(rating == "solid" for rating in state["parts"].values())
    return all_solid or state["asked"] >= STOP_AFTER


def result_has_no_number(state):
    if state["parts"]["result"] != "solid":
        return False
    return not any(
        re.search(r"\d", s["text"]) for s in state["sentences"] if state["tags"].get(s["id"]) == "result"
    )


def build_draft(state):
    """Group the user's own sentences by part. Nothing is rewritten."""
    sections = []
    for part in PARTS:
        words = [s["text"] for s in state["sentences"] if state["tags"].get(s["id"]) == part]
        title = part.title()
        if part == "result" and result_has_no_number(state):
            title += " (no number)"
        sections.append(f"{title}:\n{' '.join(words) if words else '(nothing yet)'}")
    return "\n\n".join(sections)
