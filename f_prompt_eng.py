import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key= os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API KEY not found!")

client = Groq(api_key=my_api_key)
model="openai/gpt-oss-120b"

def llm_ans(prompt):
    message={
        "role" : "user",
        "content" : prompt
    }
    messages=[message]
    response=client.chat.completions.create(model=model, messages=messages)
    return response.choices[0].message.content


bad_prompt="""
#ROLE:
You are a support assistant at a laptop company.
#TASK:
You have to classify the issue in a category.
#CONSTRAINT:
You have to categorise the issue in one of 3 categories- billing, software, hardware.
This is a customer complain:
My laptop is not working!
Classify this.
"""

print(llm_ans(bad_prompt))