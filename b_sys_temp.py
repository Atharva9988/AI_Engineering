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
content = "Suggest a name for my Software Company."

message_system={
    "role" : "system",
    "content" : "You are a brand manager who suggests name for my Construction company. The name should be one word and attractive. Suggest only one name. "
}

message = {
    "role" : role,
    "content": content,
}

messages = [message_system,message]

response = client.chat.completions.create(model=model,messages = messages, temperature=1)
# print(response)

print("--------------------------------------------------------------------------------------------")
print("XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX")
print("--------------------------------------------------------------------------------------------")

answer = response.choices[0].message.content
print(answer)
