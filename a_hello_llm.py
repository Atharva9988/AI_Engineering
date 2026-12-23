import os
from pathlib import Path
try:
    from importlib import import_module

    load_dotenv = import_module("dotenv").load_dotenv
except ModuleNotFoundError:
    def load_dotenv():
        pass
Groq = import_module("groq").Groq
load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"
role = "user"
content = "Do you Know Pratyush Narian?"
message = {
    "role" : role,
    "content": content,
}

messages = [message]

response = client.chat.completions.create(model=model,messages = messages)
print(response)

print("--------------------------------------------------------------------------------------------")
print("XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX")
print("--------------------------------------------------------------------------------------------")

answer = response.choices[0].message.content
print(answer)
