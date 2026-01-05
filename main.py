import os
import argparse
from dotenv import load_dotenv
from google import genai


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("Error reading the api key.")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()
    user_prompt = args.user_prompt

    client = genai.Client(api_key=api_key)
    content = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_prompt,
    )
    usage_metadata = content.usage_metadata

    if usage_metadata is None:
        raise RuntimeError("API request has failed")

    print(f"User prompt: {user_prompt}")
    print(f"Prompt tokens: {usage_metadata.prompt_token_count}")
    print(f"Response tokens: {usage_metadata.candidates_token_count}")
    print("Response:")
    print(content.text)


if __name__ == "__main__":
    main()
