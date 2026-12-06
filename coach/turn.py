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
BAD_REPLY = "Sorry, I couldn't read the coach's reply. Your text is saved. Add more to try again."
CUT_OFF_REPLY = "The coach's reply was cut off, so that text was not kept. Please send a shorter message."
CUT_OFF_REWRITE = "The rewrite was cut off, so it isn't shown. Your draft is kept."
HEADING = re.compile(r"(Situation|Task|Action|Result)( \(no number\))?:|\(nothing yet\)")


def new_session():
    return {
        "sentences": [],   # {"id", "text", "asked", "new", "turn"}: the user's words, the question they answered, the message number
        "parts": {part: "missing" for part in PARTS},
        "tags": {},        # sentence id -> part
        "candidates": {},  # part -> the model's question for it
        "current": None,   # {"part", "question"} being shown
        "skipped": [],     # skipped parts, oldest first; they go to the back of the queue
        "on_hold": set(),  # skipped since the last turn; not asked on the next one
        "asked": 0,        # questions shown, including skipped ones
        "messages_sent": 0,  # sends that called the model; capped by max_messages
        "usage": [],       # tokens for every model call
        "finished": False,
        "rewrite": None,
        "return_to_box": None,  # text to hand back to the user when it was not kept
    }


def new_story(state):
    """Clear the story in place. The message count and token usage belong to the session, so they stay."""
    kept = {"messages_sent": state["messages_sent"], "usage": state["usage"]}
    state.update(new_session())
    state.update(kept)


def split_sentences(text):
    """Split into sentences, dropping the headings of a pasted-back draft."""
    pieces = []
    for line in text.split("\n"):
        if not HEADING.fullmatch(line.strip()):
            pieces += re.split(r"(?<=[.!?])\s+", line)
    return [piece.strip() for piece in pieces if piece.strip()]


def model_input(state):
    """The text sent to the model. Sentences from older messages are replaced by one summary line.

    "Older" means more than history_turns messages ago. Code still keeps every sentence and tag, so the
    draft is unchanged; only what the model re-reads is shorter. New sentences are always sent in full.
    """
    limit = load_settings().get("history_turns")
    cutoff = state["messages_sent"] - limit if limit else 0
    old = [s for s in state["sentences"] if not s["new"] and s["turn"] <= cutoff]
    kept = [s for s in state["sentences"] if s not in old]
    lines, last_asked = [], None
    if old:
        tagged = []
        for part in PARTS:
            ids = [str(s["id"]) for s in old if state["tags"].get(s["id"]) == part]
            if ids:
                tagged.append(f"{part} {', '.join(ids)}")
        ratings = ", ".join(f"{part} {state['parts'][part]}" for part in PARTS)
        lines.append(f"Earlier sentences, already tagged and not shown again: {'; '.join(tagged) or 'none'}. Current ratings: {ratings}.")
    for sentence in kept:
        if sentence["asked"] and sentence["asked"] != last_asked:
            lines.append(f"Asked: {sentence['asked']}")
        last_asked = sentence["asked"]
        lines.append(f"[{sentence['id']}] {sentence['text']}")
    new = ", ".join(str(s["id"]) for s in state["sentences"] if s["new"])
    lines.append(f"NEW sentence numbers: {new}")
    return "\n".join(lines)


def parse_reply(reply, known_ids, new_ids):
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
            if item["id"] in new_ids:  # re-tags of old sentences are ignored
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


def call_model(state, kind, messages, ask):
    """Call the model once and save the tokens it used."""
    result = ask(messages)
    state["usage"].append(
        {"kind": kind, "input_tokens": result.get("input_tokens"), "output_tokens": result.get("output_tokens"),
         "attempts": result.get("attempts", 1)}
    )
    return result


def usage_summary(state):
    """Totals for the session: model calls, retries, input and output tokens. No prices are used."""
    usage = state["usage"]
    return {
        "calls": len(usage),
        "retries": sum(u.get("attempts", 1) - 1 for u in usage),
        "input_tokens": sum(u["input_tokens"] or 0 for u in usage),
        "output_tokens": sum(u["output_tokens"] or 0 for u in usage),
    }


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


def input_closed(state):
    return state["messages_sent"] >= load_settings()["max_messages"]


def add_user_text(state, text, ask=ask_model):
    """Store the user's text, ask the model, pick the next question. Return an error message or None."""
    settings = load_settings()
    state["return_to_box"] = None
    if input_closed(state):
        return f"You've reached {settings['max_messages']} messages. You can still Finish and download."
    pieces = split_sentences(text)
    if not pieces:
        return "Type something about your experience first."
    if len(pieces) > settings["max_new_sentences"]:
        state["return_to_box"] = text
        return f"That's {len(pieces)} sentences. Please send {settings['max_new_sentences']} or fewer at a time."

    asked = state["current"]["question"] if state["current"] else None
    for piece in pieces:
        state["sentences"].append(
            {"id": len(state["sentences"]) + 1, "text": piece, "asked": asked, "new": True, "turn": state["messages_sent"] + 1}
        )
    state["messages_sent"] += 1
    state["finished"], state["rewrite"] = False, None

    new = [s for s in state["sentences"] if s["new"]]  # includes any from failed calls
    known_ids = {s["id"] for s in state["sentences"]}
    new_ids = {s["id"] for s in new}
    try:
        messages = [
            {"role": "system", "content": load_system_prompt(settings)},
            {"role": "user", "content": model_input(state)},
        ]
        for attempt in range(2):  # the first try and one retry for bad JSON
            result = call_model(state, "turn", messages, ask)
            if result["cut_off"]:  # the same input would be cut off again, so no retry
                state["sentences"] = [s for s in state["sentences"] if not s["new"]]
                state["return_to_box"] = "\n".join(s["text"] for s in new)
                return CUT_OFF_REPLY
            try:
                data = parse_reply(result["reply"], known_ids, new_ids)
                break
            except ValueError:
                if attempt == 1:
                    return BAD_REPLY
    except LLMError as error:
        return f"{error} Your text is saved."

    for sentence in new:
        sentence["new"] = False
    state["tags"].update(data["tags"])
    state["parts"] = data["parts"]
    state["candidates"] = data["candidates"]
    show_next(state)
    state["on_hold"] = set()
    return None


def finish(state, ask=ask_model):
    """Stop asking and make one polished rewrite of the draft. Return an error message or None."""
    state["finished"], state["current"], state["rewrite"] = True, None, None
    if not state["tags"]:
        return "There's nothing in the draft yet, so there is nothing to rewrite."
    try:
        messages = [
            {"role": "system", "content": load_system_prompt(load_settings(), "rewrite_prompt_file")},
            {"role": "user", "content": build_draft(state)},
        ]
        result = call_model(state, "rewrite", messages, ask)
    except LLMError as error:
        return f"{error} Your draft is kept."
    if result["cut_off"]:
        return CUT_OFF_REWRITE
    if not result["reply"]:
        return "The model sent back an empty rewrite. Your draft is kept."
    state["rewrite"] = result["reply"]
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
        body = "\n".join(words) if words else "(nothing yet)"  # one sentence per line
        sections.append(f"{title}:\n{body}")
    return "\n\n".join(sections)
