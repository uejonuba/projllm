import os
import argparse
from prompts import *
from dotenv import load_dotenv
from google import genai
from google.genai import types
from call_function import *
import sys

load_dotenv()
#print("Starting main.py")

def main():
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    model_name = "gemini-2.5-flash"

    if api_key == None:
        raise Exception("Api key not found")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    prompt = args.user_prompt
    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]

    for itz in range(20):
        #print (f"Loop {itz} of 20...\n")
        response = client.models.generate_content(
            model=model_name, 
            contents=messages,
            config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt,
            temperature=0
        ),
        )

        if response == None:
            raise Exception("API Call failed")
        
        for msg in response.candidates:
            messages.append(msg.content)

        if args.verbose:
            print(f"User prompt: {prompt}\nPrompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}")

        function_call_result_list = []
        if response.function_calls != None :
            #print("Model requested tools")
            for myfunc in response.function_calls:
                function_call_result = call_function(myfunc,args.verbose)
                if function_call_result.parts == []:
                    raise Exception("Function Call Parts is empty")
                if function_call_result.parts[0].function_response == None:
                    raise Exception("Function Call Parts[0] is None")
                if function_call_result.parts[0].function_response.response == None:
                    raise Exception("Function Call Parts[0] Response is None")
                function_call_result_list.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
            #print(f"Tool response added: {function_call_result.parts[0].function_response.response}")
            messages.append(types.Content(role="user", parts=function_call_result_list))
            #print(f"Messages length is now {len(messages)}")
        else:
            print("Model gave final answer:")
            print(response.text)
            break
        if itz == 19:
            print("Failed to finish")
            return sys.exit(1)

if __name__ == "__main__":
    main()

