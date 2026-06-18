import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from call_function import available_functions, call_function
from prompt import system_prompt

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise RuntimeError("Gemini API key not found!")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages: list[types.Content] = [
    types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
]
for _ in range(20):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt, temperature=0
        ),
    )

    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)

    tokens = response.usage_metadata
    if tokens is None:
        raise RuntimeError("Unable to fetch response")
    prompt_tokens = tokens.prompt_token_count
    response_tokens = tokens.candidates_token_count

    if not response.function_calls:
        print(f"Response:\n{response.text}")
        break
    else:
        function_responses = []
        for function_call in response.function_calls:
            print(f"Calling function: {function_call.name}")
            function_call_result = call_function(function_call)
            if not function_call_result.parts:
                raise Exception("Parts list is empty")
            if not function_call_result.parts[0].function_response:
                raise Exception("No function response")
            if not function_call_result.parts[0].function_response.response:
                raise Exception("No response found")
            function_responses.append(function_call_result.parts[0])
            if args.verbose:
                print(f"User prompt: {args.user_prompt}")
                print(f"Prompt tokens: {prompt_tokens}")
                print(f"Response tokens: {response_tokens}")
                print(f"Calling function: {function_call.name}({function_call.args})")
                print(f"-> {function_call_result.parts[0].function_response.response}")
        messages.append(types.Content(role="user", parts=function_responses))
else:
    print("Something went wrong!")
