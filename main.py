import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts.prompts import system_prompt
from call_function import available_functions, call_function
import json
import sys


load_dotenv()

def main():
    generate_content(client, messages)
    

api_key= os.environ.get("OPENROUTER_API_KEY")

parser=argparse.ArgumentParser(description='Chatbot')
parser.add_argument("user_prompt", type=str, help="User Prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose")
args=parser.parse_args()

messages=[
    {"role":"system", "content":system_prompt},
    {"role":"user", "content": args.user_prompt}
]


client=OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)


def generate_content(client, messages):
    try:
        print("Hello from ia-agent!")
        for _ in range(20):
            response=client.chat.completions.create(
                model="nvidia/nemotron-3-ultra-550b-a55b:free",
                messages=messages,
                temperature=0,
                tools=available_functions
            )
            message=response.choices[0].message
            if message.tool_calls:
                if _>20:
                    print("FAIL: maximun iterations reached.")
                    sys.exit(1)
                messages.append(message)
                for tool_call in message.tool_calls:
                    result_message=call_function(tool_call, verbose=args.verbose)
                    if not result_message['content']:
                        raise Exception("Content must not be empty")
                    if args.verbose:
                        print(f"-> {result_message['content']}")
                    messages.append(result_message)

            else:
                answer=message.content
                if response.usage is not None:
                    prompt_tokens=response.usage.prompt_tokens
                    completion_tokens=response.usage.completion_tokens
                else:
                    prompt_tokens=0
                    completion_tokens=0
                if(args.verbose):
                    print("User prompt: ", args.user_prompt)
                    print("Prompt tokens: ", prompt_tokens)
                    print("Response tokens: ", completion_tokens)
                print(answer)
                break
    except RuntimeError as r:
        print(r)
        raise


if __name__ == "__main__":
    main()
