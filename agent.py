import os
import csv
import json
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])
MODEL="openai/gpt-oss-120b"

with open("gold_prices.csv", newline="") as f:
    PRICES = list(csv.DictReader(f))

def get_latest_price():
    row = PRICES[-1]
    return {
        "date": row["date"],
        "price_24k_aed_per_gram": float(row["price_24k_aed_per_gram"]),
    }

def get_price_on(date):                      # tool 2: needs one input, a date like "2026-08-25"
    for row in PRICES:                       # look through every day
        if row["date"] == date:              # found the matching date
            return {"date": date, "price_24k_aed_per_gram": float(row["price_24k_aed_per_gram"])}
    return {"error": f"No price for {date}. The data has weekdays only."}  # not found: return an error the model can read and explain

TOOLS = [                                    # a list of tool descriptions
    {
        "type": "function",                  # always "function" for this kind of tool
        "function": {
            "name": "get_latest_price",      # must match exactly what your code expects
            "description": "Get the most recent 24K gold price in the UAE in AED per gram, with its date.",  # the model reads this to decide WHEN to use it
            "parameters": {
                "type": "object",
                "properties": {},              # get_latest_price has no inputs
                "required": [],                # nothing is required
                "additionalProperties": False, # don't invent inputs
            },        
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_price_on",
            "description": "Get the 24K gold price in the UAE in AED per gram on a specific past date. Weekdays only.",
            "parameters": {
                "type": "object",
                "properties": {
                    "date": {"type": "string", "description": "The date in YYYY-MM-DD format"}  # the one input: its name, type and format
                },
                "required": ["date"],          # the model must always send a date
            },
        },
    },
]

TOOL_FUNCTIONS = { 
    "get_latest_price": get_latest_price,
    "get_price_on": get_price_on,
}

def run_agent(messages):
    for step in range(5):                    # safety limit: at most 5 rounds, so a confused model can't loop forever
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,               # the memory, like in Session 2
            tools=TOOLS,                     # NEW: send the menu with every request
        )
        msg = response.choices[0].message    # the model's reply: either a normal answer OR a tool request

        if not msg.tool_calls:               # no tool requested = the model is ready to answer
            messages.append({"role": "assistant", "content": msg.content})  # save the answer to memory
            return msg.content               # done: hand the answer back

        # if we get here, the model asked for one or more tools
        calls = []                           # rebuild the model's request so we can save it in memory
        for tc in msg.tool_calls:
            calls.append({"id": tc.id, "type": "function",
                          "function": {"name": tc.function.name, "arguments": tc.function.arguments}})
        messages.append({"role": "assistant", "content": msg.content or "", "tool_calls": calls})  # memory must show the model ASKED for the tools

        for tc in msg.tool_calls:            # run each requested tool
            name = tc.function.name          # e.g. "get_price_on"
            args = json.loads(tc.function.arguments or "{}")  # the model sends inputs as JSON text; turn them into a dict like {"date": "2026-08-25"}
            print(f"   [tool] {name}({args})")  # so you can SEE the agent working
            try:                                           # try to run the tool...
                result = TOOL_FUNCTIONS[name](**args)      # same line as before
            except Exception as e:                         # ...if anything goes wrong (wrong inputs, unknown tool name)...
                result = {"error": f"Tool failed: {e}. Check the inputs and try again."}  # ...don't crash: turn the problem into a message
            messages.append({
                "role": "tool",              # NEW role: "this is a tool result"
                "tool_call_id": tc.id,       # links this result to the request it answers
                "content": json.dumps(result),  # turn the dict back into text for the model
            })

    return "Sorry, I couldn't finish that."  
SYSTEM_PROMPT = (
    "You help one person in the UAE follow the 24K gold price. "
    "Always use the tools for prices. Never guess numbers. "
    "Always say which date a price is from. Answer in short, simple English."
)
messages = [{"role": "system", "content": SYSTEM_PROMPT}]  

while True:
    user_text = input("\nyou> ")
    if user_text == "/quit":
        break
    messages.append({"role": "user", "content": user_text})  
    print("ai>", run_agent(messages))        