import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("Error reading the api key.")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    user_prompt = args.user_prompt
    is_verbose = args.verbose
    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]

    client = genai.Client(api_key=api_key)

    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
                temperature=0,
            ),
        )

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        usage_metadata = response.usage_metadata

        if usage_metadata is None:
            raise RuntimeError("API request has failed")

        if is_verbose:
            print(f"User prompt: {user_prompt}")
            print(f"Prompt tokens: {usage_metadata.prompt_token_count}")
            print(f"Response tokens: {usage_metadata.candidates_token_count}")

        if response.function_calls:
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, is_verbose)

                if not function_call_result.parts:
                    raise Exception("The .parts list is empty!")

                if not function_call_result.parts[0].function_response:
                    raise Exception("The function_response is invalid!")

                if not function_call_result.parts[0].function_response.response:
                    raise Exception("Invalid response!")

                function_results = []
                function_results.append(function_call_result.parts[0])
                messages.append(types.Content(role="user", parts=function_results))

                if is_verbose:
                    print(
                        f"-> {function_call_result.parts[0].function_response.response}"
                    )

        else:
            print("Response:")
            print(response.text)
            return

    print("Unfortunately, the model couldn't produce a final response.")
    exit(1)


if __name__ == "__main__":
    main()
