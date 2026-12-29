# Main: the terminal chat. This is the file I run.

from config import SYSTEM_PROMPT # the text of prompts/system.md
from agent import run_agent # the loop from agent.py

messages = [{"role": "system", "content": SYSTEM_PROMPT}] # memory starts with the rules

while True:
    user_text = input("\nyou> ") # wait for you to type
    if user_text == "/quit":
        break
    messages.append({"role": "user", "content": user_text}) # save your message to memory
    print("ai>", run_agent(messages)) # run the agent and show its answer