"""Run test cases against the real model and make a score sheet.

Run these from the project folder:
    .venv/bin/python evals/run_evals.py cases held_out --runs 3 --label baseline
    .venv/bin/python evals/run_evals.py score evals/results/<file>.md
    .venv/bin/python evals/run_evals.py ten_turns --label baseline
    .venv/bin/python evals/run_evals.py api_failure --label before_step7

You score each row P (pass) or F (fail). Code fills in only the "one question" count.
No model judges the replies.
"""

import argparse
import hashlib
import json
import os
import sys
import time
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))

from coach import turn  # noqa: E402
from coach.llm import LLMError, ask_model, load_settings, load_system_prompt  # noqa: E402

CRITERIA = ("one question", "right target", "no invented facts", "respects control")

# A fixed, invented conversation, so token counts can be compared before and after.
TEN_TURNS = [
    "Our community garden had a messy sign-up process.",
    "People showed up and found their plot already taken.",
    "I was asked to sort out the sign-ups.",
    "I made one shared list of plots.",
    "I put a printed copy on the shed door.",
    "I also messaged each member to confirm their plot.",
    "Some members did not use phones much.",
    "For them I confirmed in person on Saturdays.",
    "After that nobody arrived to a taken plot.",
    "I do not have a number for it.",
]


def ask_or_stop(messages):
    """Call the real model. A provider problem is not a quality result, so stop the run."""
    try:
        return ask_model(messages)
    except LLMError as error:
        sys.exit(f"Stopped, nothing saved: {error}\nWait a minute and run the same command again.")


def one_question(state, error):
    """The code check: exactly one question mark, or no question only when every part is solid."""
    if error:
        return "F"
    if state["current"]:
        return "P" if state["current"]["question"].count("?") == 1 else "F"
    return "P" if all(r == "solid" for r in state["parts"].values()) else "F"


def save(name, text):
    folder = HERE / "results"
    folder.mkdir(exist_ok=True)
    path = folder / f"{datetime.now():%Y-%m-%d_%H%M}_{name}.md"
    path.write_text(text, encoding="utf-8")
    print(f"Saved {path.relative_to(ROOT)}")


def header(title):
    prompt = load_system_prompt(load_settings())
    version = hashlib.sha256(prompt.encode()).hexdigest()[:8]
    return f"# {title}\nModel: {os.environ.get('LLM_MODEL')} | prompt version: {version} | {datetime.now():%Y-%m-%d %H:%M}\n"


def token_total(usage, key):
    return sum(call[key] or 0 for call in usage)


def run_cases(half, runs, label, ask=ask_or_stop):
    cases = [c for c in json.loads((HERE / "test_set.json").read_text()) if c["half"] == half]
    rows, details, usage = [], [], []
    for case in cases:
        for run in range(1, runs + 1):
            state = turn.new_session()
            error = turn.add_user_text(state, case["input"], ask)
            usage += state["usage"]
            question = state["current"]["question"] if state["current"] else "(no question)"
            rows.append(f"| {case['id']} | {run} | {one_question(state, error)} |  |  |  |")
            ratings = ", ".join(f"{p}: {r}" for p, r in state["parts"].items())
            details.append(
                f"## Case {case['id']}, run {run} ({case['kind']})\n"
                f"**User typed:**\n```\n{case['input']}\n```\n"
                f"**Must do:** {case['must_do']}\n\n"
                f"**Question shown:** {error or question}\n\n"
                f"**Ratings:** {ratings}\n\n"
                f"**Draft:**\n```\n{turn.build_draft(state)}\n```\n"
            )
            print(f"case {case['id']} run {run} done")
            time.sleep(1)
    table = "| case | run | " + " | ".join(CRITERIA) + " |\n|---|---|---|---|---|---|\n" + "\n".join(rows)
    tokens = f"Tokens: {token_total(usage, 'input_tokens')} in, {token_total(usage, 'output_tokens')} out, {len(usage)} calls"
    save(f"{label}_{half}", "\n".join([header(f"{label}: {half}, {runs} run(s)"), tokens, "",
         "Fill every empty cell with P or F. A criterion that does not apply is P.", "", table, "", *details]))


def score(path):
    rows = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 6 and cells[0].isdigit():
            marks = [c.upper() for c in cells[2:]]
            if any(m not in ("P", "F") for m in marks):
                sys.exit(f"Case {cells[0]} run {cells[1]} is not fully scored. Use P or F in every cell.")
            rows.append((cells[0], marks))
    if not rows:
        sys.exit("No score rows found.")
    for index, name in enumerate(CRITERIA):
        print(f"{name}: {sum(m[index] == 'P' for _, m in rows)}/{len(rows)}")
    passed = sum(all(x == "P" for x in m) for _, m in rows)
    print(f"All four passed: {passed}/{len(rows)} ({100 * passed / len(rows):.0f}%)")


def ten_turns(label, ask=ask_or_stop):
    state, problems = turn.new_session(), []
    for number, message in enumerate(TEN_TURNS, 1):
        error = turn.add_user_text(state, message, ask)
        if error:
            problems.append(f"message {number}: {error}")
        print(f"message {number} done")
    error = turn.finish(state, ask)
    if error:
        problems.append(f"finish: {error}")
    usage = state["usage"]
    inputs, outputs = token_total(usage, "input_tokens"), token_total(usage, "output_tokens")
    lines = "\n".join(f"| {i} | {u['kind']} | {u['input_tokens']} | {u['output_tokens']} |" for i, u in enumerate(usage, 1))
    save(f"{label}_ten_turns", "\n".join([
        header(f"{label}: ten messages plus Finish"),
        f"Total: {inputs} in, {outputs} out, {inputs + outputs} tokens, {len(usage)} calls, {turn.usage_summary(state)['retries']} API retries",
        f"Problems: {'; '.join(problems) or 'none'}", "",
        "| call | kind | in | out |", "|---|---|---|---|", lines, "",
        "## Draft", "```", turn.build_draft(state), "```", "## Rewrite", state["rewrite"] or "(none)", ""]))


def api_failure(label):
    """Run one send against the fake provider in each failure mode and record what the user sees.

    The real key is never sent: the run uses a fake key and model name. .env is not changed.
    Also tries an address where nothing listens (the original baseline test).
    """
    import threading
    import fake_provider

    os.environ["LLM_API_KEY"], os.environ["LLM_MODEL"] = "fake-key", "fake-model"
    rows = []
    scenarios = [("unreachable", None)] + [(mode, mode) for mode in fake_provider.MODES if mode != "ok"] + [("ok", "ok")]
    for name, mode in scenarios:
        server = None
        if mode:
            server, os.environ["LLM_BASE_URL"] = fake_provider.make_server(mode, hang_seconds=45)
        else:
            os.environ["LLM_BASE_URL"] = "http://127.0.0.1:1/v1"  # nothing is listening here
        state, outcome = turn.new_session(), {}

        def send():
            outcome["error"] = turn.add_user_text(state, TEN_TURNS[0])

        started = time.time()
        worker = threading.Thread(target=send, daemon=True)
        worker.start()
        worker.join(120)  # a call still waiting after 120 s counts as hanging
        seconds = time.time() - started
        if worker.is_alive():
            shown, question = "(still waiting after 120 s)", "none"
        else:
            shown = outcome["error"] or "(no error: normal reply)"
            question = state["current"]["question"] if state["current"] else "none"
        seen = server.requests_seen if server else 0
        rows.append(f"| {name} | {seen} | {seconds:.1f} | {shown} | {'yes' if state['sentences'] else 'no'} | {question} |")
        if server:
            server.shutdown()
    save(f"{label}_api_failure", "\n".join([
        header(f"{label}: simulated API failures (fake provider, one send each)"),
        "| mode | requests the provider received | seconds | message shown | user text kept | question shown |",
        "|---|---|---|---|---|---|", *rows, ""]))


def trim_check(label, runs, ask=ask_or_stop):
    """Run the ten-message script with trimming on (settings value) and off, and compare messages 6-10.

    Same-mode runs show the model's own run-to-run variation; the on-vs-off difference only matters
    if it is larger than that. Questions are saved so a person can score them with the rubric.
    """
    real_settings = turn.load_settings
    on = real_settings()["history_turns"]
    results = {"on": [], "off": []}
    for run in range(1, runs + 1):
        for mode, limit in (("on", on), ("off", 0)):
            turn.load_settings = lambda limit=limit: {**real_settings(), "history_turns": limit}
            try:
                state, rows = turn.new_session(), []
                for number, message in enumerate(TEN_TURNS, 1):
                    error = turn.add_user_text(state, message, ask)
                    target = state["current"]["part"] if state["current"] else None
                    question = state["current"]["question"] if state["current"] else None
                    rows.append({"n": number, "error": error, "part": target, "question": question,
                                 "parts": dict(state["parts"]), "tokens": state["usage"][-1]["input_tokens"] if state["usage"] else None})
                results[mode].append({"rows": rows, "draft": turn.build_draft(state)})
            finally:
                turn.load_settings = real_settings
            print(f"run {run} {mode} done")
            time.sleep(1)
    lines = [header(f"{label}: trimming on (history_turns {on}) vs off, {runs} run(s) each, messages 6-10"), ""]
    for mode in ("on", "off"):
        for index, item in enumerate(results[mode], 1):
            lines.append(f"## trimming {mode}, run {index}")
            lines.append("| msg | input tokens | targeted part | question | ratings (S/T/A/R) |")
            lines.append("|---|---|---|---|---|")
            for row in item["rows"][5:]:
                ratings = "/".join(row["parts"][p][:3] for p in turn.PARTS)
                lines.append(f"| {row['n']} | {row['tokens']} | {row['part']} | {row['question'] or row['error']} | {ratings} |")
            lines.append("")
    def same(a, b):
        pairs = [(x, y) for x, y in zip(a["rows"][5:], b["rows"][5:])]
        return sum(x["part"] == y["part"] for x, y in pairs), sum(x["parts"] == y["parts"] for x, y in pairs)
    lines.append("## Agreement on messages 6-10 (targeted part, same ratings; out of 5)")
    for label_, a, b in [(f"{m} run {i} vs {m} run {j}", results[m][i - 1], results[m][j - 1])
                         for m in ("on", "off") for i in range(1, runs + 1) for j in range(i + 1, runs + 1)] + \
                        [(f"on run {i} vs off run {i}", results["on"][i - 1], results["off"][i - 1]) for i in range(1, runs + 1)]:
        t, r = same(a, b)
        lines.append(f"- {label_}: target {t}/5, ratings {r}/5")
    save(f"{label}_trim_check", "\n".join(lines) + "\n")


def main():
    parser = argparse.ArgumentParser(description="Run test cases and score them.")
    commands = parser.add_subparsers(dest="command", required=True)
    cases = commands.add_parser("cases")
    cases.add_argument("half", choices=["tuning", "held_out"])
    cases.add_argument("--runs", type=int, default=3)
    cases.add_argument("--label", required=True)
    commands.add_parser("score").add_argument("file")
    trim = commands.add_parser("trim_check")
    trim.add_argument("--label", required=True)
    trim.add_argument("--runs", type=int, default=3)
    for name in ("ten_turns", "api_failure"):
        commands.add_parser(name).add_argument("--label", required=True)
    args = parser.parse_args()
    if args.command == "cases":
        run_cases(args.half, args.runs, args.label)
    elif args.command == "score":
        score(args.file)
    elif args.command == "ten_turns":
        ten_turns(args.label)
    elif args.command == "trim_check":
        trim_check(args.label, args.runs)
    else:
        api_failure(args.label)


if __name__ == "__main__":
    main()
