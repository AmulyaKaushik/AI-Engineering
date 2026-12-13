import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("api Error")

client = Groq(api_key = my_api_key)
model = "openai/gpt-oss-120b"

role = "user"
prompt = "suggest a name for my food company"

#System
message_system = {
    "role": "system",
    "content": "you are a brand manager who suggests name for my company. name should be in one word, suggest only one name"
}

#message me role and content
message = {
    "role" : role,
    "content" : prompt
}
messages = [message_system, message]
#temperatue by default is 0 meaning safe. range is [0, 2]
response = client.chat.completions.create(model = model, messages = messages, temperature = 2)

print("###########################")

answer = response.choices[0].message.content
print(answer)