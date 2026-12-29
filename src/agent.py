# Agent: the loop that sends messages to the model, runs the tools it asks for, and returns the answer.

import json
from groq import Groq
from config import SETTINGS, GROQ_API_KEY # settings and key come from config.py
from tools import TOOLS, TOOL_FUNCTIONS # the menu and the name-to-function map come from tools.py

client = Groq(api_key=GROQ_API_KEY)

def run_agent(messages):
    for step in range(SETTINGS["max_steps"]): # the limit comes from settings.yaml
        response = client.chat.completions.create(
            model=SETTINGS["model"], #the model comes from settings.yaml
            messages=messages, # the whole conversation so far
            tools=TOOLS, # the menu, sent with every request
        )
        msg = response.choices[0].message # either a normal answer OR a tool request

        if not msg.tool_calls: # no tool requested = this is the final answer
            messages.append({"role": "assistant", "content": msg.content}) # save it to memory
            return msg.content # done: leave the function

        calls = [] # rebuild the model's request so we can save it
        for tc in msg.tool_calls:
            calls.append({"id": tc.id, "type": "function",
                          "function": {"name": tc.function.name, "arguments": tc.function.arguments}})
        messages.append({"role": "assistant", "content": msg.content or "", "tool_calls": calls})  # memory shows the model ASKED

        for tc in msg.tool_calls: # run each requested tool
            name = tc.function.name
            try:
                args = json.loads(tc.function.arguments or "{}") # JSON text -> dict; inside try, so badly formed JSON is caught too
                print(f"   [tool] {name}({args})") # so you can see the agent working
                result = TOOL_FUNCTIONS[name](**args) # find the function and run it; ** turns the dict into named inputs
            except Exception as e: # bad JSON, wrong inputs or an unknown tool
                result = {"error": f"Tool failed: {e}. Check the inputs and try again."}  # tell the model instead of crashing
            messages.append({
                "role": "tool", # this message is a tool result
                "tool_call_id": tc.id, # which request it answers
                "content": json.dumps(result), # dict -> text, because the model reads text
            })

    return "Sorry, I couldn't finish that." # reached the step limit without an answer