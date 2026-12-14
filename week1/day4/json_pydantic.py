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

#stucture it
from pydantic import BaseModel

class Ticket(BaseModel):
    name:str
    email:str
    issue:str

schema = Ticket.model_json_schema()

response_format = {
    "type" : "json_object"
}

system_prompt = f"""
Extact the personal information from the ticket strictly bases on this schema and give a json output.
{schema}
"""

message_prompt = {
    "role" : "system",
    "content" : system_prompt
}

text = "Hello, my name is Amulya. I have an iphone which is not working at all. My address is Delhi. My email is abc@gmail.com. My contact number is 1234567891"
prompt = f"""
This is a customer ticket. Please extact the personal information from {text}
"""

#message me role and content
message = {
    "role" : role,
    "content" : prompt
}

messages = [message_prompt, message]
response = client.chat.completions.create(model = model, messages = messages, response_format = response_format)

print("###########################")

answer = response.choices[0].message.content
print(answer)

# how to read the json data now

import json
raw_data = answer
data_file = json.loads(raw_data)
ticket = Ticket(**data_file)

print(ticket.name)
print(ticket.email)
print(ticket.issue)