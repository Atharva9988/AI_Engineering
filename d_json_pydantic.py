
import os
from contextlib import suppress
from importlib import import_module

with suppress(ModuleNotFoundError):
    load_dotenv = import_module("dotenv").load_dotenv
    load_dotenv()

Groq = import_module("groq").Groq

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"


# Pydantic Model
from pydantic import BaseModel

class Ticket(BaseModel):
    name: str | None
    email: str | None
    issue: str | None


schema = Ticket.model_json_schema()


# JSON Response Format
response_format = {
    "type": "json_object"
}


# System Prompt
system_prompt = f"""
You are a customer support ticket information extractor.

Extract the following information from the customer ticket:
- name
- email
- issue

Follow this JSON schema:
{schema}

Rules:
1. Return only valid JSON.
2. If any information is missing, use null.
3. Do not invent information.
"""


# Customer Ticket
text = """
Hello My Name is Atharva.
I purchased an iPhone which is not working.
My email is xyz@gmail.com.
My contact number is 87621.
"""

prompt = f"""
Extract the required information from this customer ticket:

{text}
"""


messages = [
    {
        "role": "system",
        "content": system_prompt
    },
    {
        "role": "user",
        "content": prompt
    }
]


# API Call
response = client.chat.completions.create(
    model=model,
    messages=messages,
    response_format=response_format
)


answer = response.choices[0].message.content

print(answer)


# Validate JSON using Pydantic
ticket = Ticket.model_validate_json(answer)

print("\nValidated Pydantic Object:")
print(ticket)
print("\nPython Dictionary:")
print(ticket.model_dump())


import json
raw_json=answer
data_file=json.loads(raw_json)
ticket=Ticket(**data_file)

print(ticket.name)
print(ticket.email)
print(ticket.issue)