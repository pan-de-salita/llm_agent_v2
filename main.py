import argparse
import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from call_function import available_functions, call_function
from config import MAX_ITERATION
from prompts import system_prompt

MODEL = "openrouter/free"


def main() -> None:
    api_key = get_api_key_from_env()

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=api_key)
    messages = [
        {
            "role": "system",
            "content": system_prompt,
        },
        {
            "role": "user",
            "content": args.user_prompt,
        },
    ]

    final_response = None
    for i in range(MAX_ITERATION):
        response = client.chat.completions.create(
            model=MODEL, messages=messages, tools=available_functions
        )

        if response.usage is None:
            raise RuntimeError("API request failed.")

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")

        message = response.choices[0].message
        messages.append(message)

        tool_calls = message.tool_calls
        if tool_calls:
            for tc in tool_calls:
                tc_result = call_function(tc, args.verbose)

                if tc_result.get("content") is None:
                    raise ValueError(f"Error: Tool call to {tc} failed")

                if args.verbose:
                    print(f"-> {tc_result['content']}")

                messages.append(tc_result)
        else:
            final_response = message.content
            break

    print(final_response)
    return final_response


def get_api_key_from_env() -> str:
    load_dotenv()
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("LLM API key not found. Check your .env")
    return api_key


if __name__ == "__main__":
    main()
