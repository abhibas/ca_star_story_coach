"""The one place that talks to the model.

Not run directly. To try it, from the project folder:
    .venv/bin/python ask.py "hi"
"""

import json
import os
import time
from pathlib import Path

# "openai" is the client library for the OpenAI-style web API. OpenRouter and many
# other providers accept the same requests, so this does not need an OpenAI account.
# LLM_BASE_URL in .env decides where requests actually go.
import openai
from dotenv import load_dotenv

ROOT = Path(__file__).parent.parent
ENV_NAMES = ("LLM_API_KEY", "LLM_BASE_URL", "LLM_MODEL")
TIMEOUT_SECONDS = 30  # without this the library would wait up to 10 minutes
RETRY_WAITS = (1, 2)  # seconds to wait before retry 1 and retry 2; so up to 3 attempts in all


class LLMError(Exception):
    """A problem described in plain words, safe to show to the user."""


def load_settings():
    return json.loads((ROOT / "settings.json").read_text(encoding="utf-8"))


def load_system_prompt(settings, key="prompt_file"):
    """Return the prompt text from the file that settings.json names under this key."""
    path = ROOT / settings[key]
    if not path.is_file():
        raise LLMError(f"Missing prompt file: {settings[key]}. Check {key} in settings.json.")
    return path.read_text(encoding="utf-8").strip()


def ask_model(messages):
    """Send a list of messages. Return the reply, whether it was cut off, and token usage."""
    settings = load_settings()
    load_dotenv(ROOT / ".env")
    missing = [name for name in ENV_NAMES if not os.environ.get(name)]
    if missing:
        raise LLMError(f"Missing {', '.join(missing)}. Add it to .env, then run: python setup_check.py")

    # max_retries=0 turns off the library's own retries; we retry below, so we can choose what to retry.
    client = openai.OpenAI(
        base_url=os.environ["LLM_BASE_URL"],
        api_key=os.environ["LLM_API_KEY"],
        max_retries=0,
        timeout=TIMEOUT_SECONDS,
    )
    attempts = 0
    while True:
        attempts += 1
        try:
            response = client.chat.completions.create(
                model=os.environ["LLM_MODEL"],
                messages=messages,
                max_tokens=settings["max_reply_tokens"],
            )
            break
        except (openai.APIConnectionError, openai.APIStatusError) as error:
            # Retry only temporary problems: nothing answered, too slow, rate limit, or a provider-side error.
            # A wrong key, bad request or missing model (4xx) would fail again, so those are not retried.
            status = getattr(error, "status_code", None)
            temporary = status is None or status in (408, 429) or status >= 500
            if temporary and attempts <= len(RETRY_WAITS):
                time.sleep(RETRY_WAITS[attempts - 1])
                continue
            if isinstance(error, openai.APITimeoutError):
                raise LLMError("The model took too long to answer. Please try again.")
            if isinstance(error, openai.APIConnectionError):
                raise LLMError("Couldn't reach the model provider. Check your internet connection and LLM_BASE_URL.")
            if status == 429:
                raise LLMError("The model is busy or you hit a rate limit. Wait a minute and try again.")
            if status >= 500:
                raise LLMError("The model service is having trouble right now. Please try again in a minute.")
            raise LLMError(f"The provider returned error {status}. Run: python setup_check.py")

    if not response.choices:
        raise LLMError("The model sent back an empty reply. Try again.")
    choice = response.choices[0]
    usage = response.usage
    return {
        "reply": (choice.message.content or "").strip(),  # may be empty; the caller decides
        "cut_off": choice.finish_reason == "length",
        "input_tokens": usage.prompt_tokens if usage else None,
        "output_tokens": usage.completion_tokens if usage else None,
        "attempts": attempts,  # 1 means no retry was needed
    }
