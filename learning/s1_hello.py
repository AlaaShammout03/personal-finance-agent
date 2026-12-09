import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"], 
    base_url="https://api.groq.com/openai/v1"
)

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    max_tokens=1000,
    reasoning_effort="low",
    messages=[
        {"role": "system", "content": "You are a strict university professor."},
        {"role" : "user" , "content": "Explain what an AI agent is in two sentences." }
    ],
)

print(response.choices[0].message.content)