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

# step 1 - knowledge base
knowledge_base = {
    "age" : "The age of Amulya is 23 years",
    "college" : "The college of Amulya is JIIT"
}

#step 2 - retrival
def retrive_info(question):
    question = question.lower()
    if "age" in question:
        return knowledge_base["age"]
    elif "college" in question:
        return knowledge_base["college"]
    else:
        return None

#step 3 - augmented llm call
def ask_llm(question):
    context = retrive_info(question)
    sys_prompt = f"Answer in one line only. Answer only based on this context {context}. Do not hallucinate"
    sys_message = {
        "role" : "system",
        "content" : sys_prompt
    }
    message = {
        "role" : "user",
        "content" : question
    }
    messages = [sys_message, message]
    response = client.chat.completions.create(model = model, messages = messages)
    answer = response.choices[0].message.content
    return answer

# question = "what is Amulya's age?"
# question = "what college does amulya study in?"
# question = "what is Amulya's agge?" # loses context if there is spelling mistake
question = "how old is Amulya" # loses context if the keyword doesn't match. same meaning words context lost.

print(ask_llm(question))