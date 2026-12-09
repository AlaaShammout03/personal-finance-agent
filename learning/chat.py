import os
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])
MODEL = "openai/gpt-oss-120b"

SYSTEM_PROMPT = "you help one person in the UAE learn about gold. Answer in short, simple Emglish. never guess prices."
messages=[{"role": "system", "content": SYSTEM_PROMPT}]

while True:
    user_text=input("you> ")

    if user_text =="/quit":
        break
    if user_text=="/reset":
        messages = messages[:1]
        print("Memory cleared.")
        continue
    if user_text=="/history":
        for m in messages:
            print(m["role"],":",m["content"][:60])
        continue

    messages.append({"role":"user", "content": user_text})

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
    )

    reply=response.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    print("ai>", reply)    