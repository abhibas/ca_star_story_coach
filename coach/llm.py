"""The one place that talks to the model.

Not run directly. To try it, from the project folder:
    .venv/bin/python ask.py "hi"
"""

import json
import os
from pathlib import Path

# "openai" is the client library for the OpenAI-style web API. OpenRouter and many
# other providers accept the same requests, so this does not need an OpenAI account.
# LLM_BASE_URL in .env decides where requests actually go.
import openai
from dotenv import load_dotenv

ROOT = Path(__file__).parent.parent
ENV_NAMES = ("LLM_API_KEY", "LLM_BASE_URL", "LLM_MODEL")


class LLMError(Exception):
    """A problem described in plain words, safe to show to the user."""


def load_settings():
    # max_messages is not used yet: there is no conversation history until later steps.
    return json.loads((ROOT / "settings.json").read_text(encoding="utf-8"))


def load_system_prompt(settings):
    """Return the system prompt text from the file named in settings.json."""
    path = ROOT / settings["prompt_file"]
    if not path.is_file():
        raise LLMError(f"Missing prompt file: {settings['prompt_file']}. Check prompt_file in settings.json.")
    return path.read_text(encoding="utf-8").strip()


def ask_model(messages):
    """Send a list of messages. Return the reply, whether it was cut off, and token usage."""
    settings = load_settings()
    load_dotenv(ROOT / ".env")
    missing = [name for name in ENV_NAMES if not os.environ.get(name)]
    if missing:
        raise LLMError(f"Missing {', '.join(missing)}. Add it to .env, then run: python setup_check.py")

    # max_retries=0 turns off the library's automatic retries. We add our own in step 7.
    client = openai.OpenAI(
        base_url=os.environ["LLM_BASE_URL"],
        api_key=os.environ["LLM_API_KEY"],
        max_retries=0,
    )
    try:
        response = client.chat.completions.create(
            model=os.environ["LLM_MODEL"],
            messages=messages,
            max_tokens=settings["max_reply_tokens"],
        )
    except openai.APIConnectionError:
        raise LLMError("Couldn't reach the model provider. Check your internet connection and LLM_BASE_URL.")
    except openai.APIStatusError as error:
        if error.status_code == 429:
            raise LLMError("The model is busy or you hit a rate limit. Wait a minute and try again.")
        raise LLMError(f"The provider returned error {error.status_code}. Run: python setup_check.py")

    if not response.choices or not response.choices[0].message.content:
        raise LLMError("The model sent back an empty reply. Try again.")
    choice = response.choices[0]
    usage = response.usage
    return {
        "reply": choice.message.content.strip(),
        "cut_off": choice.finish_reason == "length",
        "input_tokens": usage.prompt_tokens if usage else None,
        "output_tokens": usage.completion_tokens if usage else None,
    }
