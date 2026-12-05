"""Send one message to the model and print the reply.

Run it from the project folder, with the message in quote marks:
    .venv/bin/python ask.py "hi"
"""

import sys

from coach.llm import LLMError, ask_model, load_settings, load_system_prompt


def main():
    if len(sys.argv) != 2 or not sys.argv[1].strip():
        sys.exit('Use it like this: python ask.py "your message"')

    try:
        messages = [
            {"role": "system", "content": load_system_prompt(load_settings())},
            {"role": "user", "content": sys.argv[1]},
        ]
        result = ask_model(messages)
    except LLMError as error:
        sys.exit(str(error))

    print(result["reply"] or "(The model sent back an empty reply.)")
    print(f"\nTokens: {result['input_tokens']} in, {result['output_tokens']} out")
    if result["cut_off"]:
        print("Warning: the reply was cut off at the token limit.")


if __name__ == "__main__":
    main()
