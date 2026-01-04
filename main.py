import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function
from config import MAX_ITERS


def main():
    parser = argparse.ArgumentParser(description="AI Code Assistant")
    parser.add_argument("user_prompt", type=str, help="Prompt to send to Gemini")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("api key is empty, please create paste it into a .env file")

    client = genai.Client(api_key=api_key)
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n")

    
    for i in range(MAX_ITERS):
        response = generate_content(client, messages, args.verbose)
        print(f"Iteration {i}, function_calls: {bool(response.function_calls)}")
        if response.candidates:
            for x in response.candidates:
                messages.append(x.content)
        if response.function_calls:
            function_responses = []
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, args.verbose)
                if (
                    not function_call_result.parts
                    or not function_call_result.parts[0].function_response
                    or not function_call_result.parts[0].function_response.response
                ):
                    raise RuntimeError("Empty function response")
                    
                function_responses.append(function_call_result.parts[0])
            messages.append(
            types.Content(role="tool", parts=function_responses)
            )
        else:
            print("Final response:")
            print(response.text)
            break

def generate_content(client, messages, verbose):
        response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=messages, 
        config=types.GenerateContentConfig(tools= [available_functions], system_instruction=system_prompt)

        )

        usage = response.usage_metadata
        if usage is None:
            raise RuntimeError("API is not working correctly")

        if verbose:
            print(f"Prompt tokens:{usage.prompt_token_count}")
            print(f"Response tokens:{usage.candidates_token_count}")
        
        return response
        

if __name__ == "__main__":
    main()