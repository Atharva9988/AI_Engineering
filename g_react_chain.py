import os
import re
import time
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key= os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API KEY not found!")

client=Groq(api_key=my_api_key)
model="openai/gpt-oss-120b"

#tools
def get_product_price(product):
    if product == 'iPhone 18':
        return 1000
    elif product == 'iphone 15':
        return 500
    else:
        return 0

def calculator(expression):
    try:
        return eval(expression)
    except Exception:
        return "calc error!"

tools = {
    "get_product_price": get_product_price,
    "calculator": calculator
}

system_prompt = """
You are a shoping assistant.

You have these tools:
get_product_price(product)
calculator(expression)
IMPORTANT:
Call tools exactly if required as shown:

Action: get_product_price("iPhone 17")
Action: calculator("5000-1800")

Never write:
calculator(expression="5000-1800")

Follow these rules:
1. Decide what we need to do next.
2. Call ONLY ONE tool at a time.
3. After writting an Action STOP Immidiately.
4. Never guess or invent an Observation.
5. Wait untill you receive an Observation.
6. Then decide your next action.
7. When the task is complete, give the Final Answer.

Format:
Thought: what you need to do
Action: tool_name(argument)

When Finished:

Final Answer: Your Answer.
"""

def run_agent(question):
    messages=[
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": question
        }
    ]

    for step in range(5):

        print("\n-------------")
        print("STEP",step+1)
        print("----------------")

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages,
            temperature=0
        )

        answer = response.choices[0].message.content

        print(answer)

        if "Final Answer:" in answer:
            break


        if match := re.search(
            r"Action:\s*(\w+)\((.*?)\)",
            answer
        ):

            tool_name = match[1]
            tool_input = match[2]
            tool_input = tool_input.strip()
            tool_input = tool_input.strip('"')

            if tool_name in tools:
                tool = tools[tool_name]
                observation = tool(tool_input)

            else: 
                observation = "Tool not found"


            print(
                "Observation:",
                observation
            )

            messages.append({
                "role": "assistant",
                "content": answer
            })

            messages.append({
                "role": "user",
                "content": f"Observation: {observation}"
            })
            time.sleep(5)


prompt="""
I have 5000 rupees. What is the price of an iPhone 17?
and how much money will i be left with?
"""
run_agent(prompt )