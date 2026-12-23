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
# //3 prompts
prompt1 = "HI!"
prompt2 = "Explain travel to Germany for job in Detail under 50 words."
prompt3 = "Write 500 word essay on AI Jobs in Germany"

prompts = [prompt1,prompt2, prompt3]
for prompt in prompts:
    message={
        "role": role,
        "content": prompt
    }
    messages=[message]
    response = client.chat.completions.create(model=model,messages = messages, max_tokens=5000)
    usage=response.usage
    print(f"Prompt: {prompt} -->your tokens: {usage.prompt_tokens} completion_tokens: {usage.completion_tokens} total tokens: {usage.total_tokens} Finish Reason:{response.choices[0].finish_reason}")

# content = "Do you Know Pratyush Narian?"
# message = {
#     "role" : role,
#     "content": content,
# }

# messages = [message]


# print(response)

# print("--------------------------------------------------------------------------------------------")
# print("XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX")
# print("--------------------------------------------------------------------------------------------")

# answer = response.choices[0].message.content
# print(answer)
