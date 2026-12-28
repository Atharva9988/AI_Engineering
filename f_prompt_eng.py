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
You have to categorise the issue in one of 3 categories- billing, technical, Exchange.
#OUTPUT FORMAT:
your answer should be in 1 word followed by 2-3 lines of proper expalination.
# EXAMPLE:
like if a user complains for a refund the category be in Exchange.
#FALLBACK
if the issue is unrelated to any category in constraint then answer OTHER.
My neibghour shifted her flat far.
Classify this.
"""

print(llm_ans(bad_prompt))