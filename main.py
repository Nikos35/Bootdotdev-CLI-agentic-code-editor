import os
from dotenv import load_dotenv
from google import genai 
from google.genai import types
import sys

from functions.get_files_info import get_files_info, schema_get_files_info

from functions.write_file import schema_write_file
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.call_function import call_function

from prompts import system_prompt


available_functions = types.Tool(function_declarations=[schema_get_files_info, schema_write_file, schema_get_file_content, schema_run_python_file])


def main(): 
    load_dotenv()

    verbose = '--verbose' in sys.argv

    args = []
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)

    if not args:
        print("AI Code Assistant")
        print('\nUsage: python main.py "your prompt here" [--verbose]')
        print('Example: python main.py "How do I fix the calculator?"')
        sys.exit(1)
    
    
    api_key = os.environ.get('GEMINI_API_KEY')
    client = genai.Client(api_key=api_key)




    user_prompt = ' '.join(args)

    if verbose:
        print(f"User prompt: {user_prompt}\n")


    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)])
    ]

    generate_content(client, messages, verbose)


def generate_content(client, messages, verbose):
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt),
    )
    if verbose:
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)
    print("Response:")


    if response.function_calls:
        mystery_list = []

        for function_call_part in response.function_calls:
            
            result = call_function(function_call_part, verbose)
            mystery_list.append(result.parts[0].function_response.response)


            if verbose:
                print(f"-> {result.parts[0].function_response.response}")

    else:
        print(response.text)

    
    

if __name__ == "__main__":
    main()
