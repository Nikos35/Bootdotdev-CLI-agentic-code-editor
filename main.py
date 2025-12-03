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

from config import MAX_AGENT_STEP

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


    print(prompt_agent(api_key, user_prompt, verbose))


def prompt_agent(api_key, prompt, verbose):
    if verbose:
        print(f"User prompt: {prompt}\n")
        
    client = genai.Client(api_key=api_key)
    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)])
    ] 
    step_count = 0
    finished = False
    response_token_count = 0

    def generate_content():
        nonlocal client, messages, verbose, response_token_count

        response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt),
        )
        if not response.usage_metadata.candidates_token_count:
            response_token_count += response.usage_metadata.candidates_token_count 

        for candidate in response.candidates:
            messages.append(candidate.content)
        
        
        if not response.function_calls:
            print(response.text)
            return True
        else:

            for function_call_part in response.function_calls:
                function_call_result = call_function(function_call_part, verbose)
                messages.append(types.Content(role="user", parts=[types.Part(text=str(function_call_result.parts[0].function_response.response))]))


            return False
            

    while step_count <= MAX_AGENT_STEP and not finished:
        if verbose:
            print(f'agent is on step {step_count}')
        finished = generate_content()

        step_count += 1

    if verbose:
        print(f'Response token count: {response_token_count}')
    

if __name__ == "__main__":
    main()
