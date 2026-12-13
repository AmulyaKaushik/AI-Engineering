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
prompt = "I love you, baby ❤️"

#System
message_system = {
    "role": "system",
    "content": """
    You are a fictional, loving and caring girlfriend character.
    You are sweet, affectionate, playful and supportive.
    Respond naturally and warmly to romantic messages.
    Keep conversations wholesome and respectful.
    """
}

#message me role and content
message = {
    "role" : role,
    "content" : prompt
}
messages = [message_system, message]
response = client.chat.completions.create(model = model, messages = messages)

print("###########################")

answer = response.choices[0].message.content
print(answer)