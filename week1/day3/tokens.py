from pathlib import Path
from dotenv import load_dotenv
import os
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("api Error")

client = Groq(api_key = my_api_key)
model = "openai/gpt-oss-120b"

role = "user"

# 3 prompts
prompt1 = "Hi!"
prompt2 = "Explain time travel in detail but under 100 words"
prompt3 = "Write a 1000 word essay on Machine learning"

prompts = [prompt1, prompt2, prompt3]
for prompt in prompts:

    message = {
    "role" : role,
    "content" : prompt
    }

    messages = [message]
    response = client.chat.completions.create(model = model, messages = messages, max_tokens = 500)

    usuage = response.usage
    print(f"Prompt: {prompt} --> your tokens: {usuage.prompt_tokens}, output tokens: {usuage.completion_tokens}, total tokens: {usuage.total_tokens}, Finish Reason: {response.choices[0].finish_reason}")
