# Tools: the price data, the functions the agent can use, and the menu that describes them to the model.

import csv
from config import DATA_DIR # the data folder from src/config.py

with open(DATA_DIR / "gold_prices.csv", newline="") as f:
    PRICES = list(csv.DictReader(f))  # turn the CSV into a list of dicts one per row

def get_latest_price(): #tool 1: no inputs, just return the most recent price
    row = PRICES[-1]  # the last row is the most recent date
    return {
        "date": row["date"],
        "price_24k_aed_per_gram": float(row["price_24k_aed_per_gram"]),
    }

def get_price_on(date): # tool 2: needs one input, a date like "2026-08-25"
    for row in PRICES:  # look through every day
        if row["date"] == date:  # found the matching date
            return {"date": date, "price_24k_aed_per_gram": float(row["price_24k_aed_per_gram"])}
    return {"error": f"No price for {date}. The data has weekdays only."}  # not found: return an error the model can read and explain

def compare_prices(date1, date2): # tool 3: needs two dates, the earlier one first
    result1 = get_price_on(date1)  # reuse tool 2 to find the first price
    result2 = get_price_on(date2)  # and the second price
    if "error" in result1:  # no price for date1 (e.g. a weekend)
        return result1  # stop and give the model the error message
    if "error" in result2:  # same check for date2
        return result2

    price1 = result1["price_24k_aed_per_gram"]  # the key must match what get_price_on returns
    price2 = result2["price_24k_aed_per_gram"]
    change = price2 - price1  # negative = the price fell
    change_pct = change / price1 * 100  # divide by the FIRST price: the change is measured from where it started

    return {
        "date1": date1,
        "price1_aed_per_gram": price1,
        "date2": date2,
        "price2_aed_per_gram": price2,
        "change_aed_per_gram": round(change, 2), # round only at the end, so the % stays accurate
        "change_pct": round(change_pct, 2),
    }

TOOLS = [  # a list of tool descriptions
    {
        "type": "function",  # always "function" for this kind of tool
        "function": {
            "name": "get_latest_price",  # must match exactly what your code expects
            "description": "Get the most recent 24K gold price in AED per gram, with its date. This is the world price converted to AED, not a UAE shop price.",  # the model reads this to decide WHEN to use it
            "parameters": {
                "type": "object",
                "properties": {},  # get_latest_price has no inputs
                "required": [],  # nothing is required
                "additionalProperties": False,  # don't invent inputs
            },        
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_price_on",
            "description": "Get the 24K gold price in AED per gram on a specific past date. This is the world price converted to AED, not a UAE shop price. Weekdays only.",
            "parameters": {
                "type": "object",
                "properties": {
                    "date": {"type": "string", "description": "The date in YYYY-MM-DD format"}  # the one input: its name, type and format
                },
                "required": ["date"],  # the model must always send a date
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "compare_prices",  # must match the function name exactly
            "description": "Compare the 24K gold price on two dates. Returns both prices and the change in AED per gram and in %. Use this for any change between two dates.",  # tells the model WHEN to use it
            "parameters": {
                "type": "object",
                "properties": {
                    "date1": {"type": "string", "description": "The earlier date in YYYY-MM-DD format"},
                    "date2": {"type": "string", "description": "The later date in YYYY-MM-DD format"},
                },
                "required": ["date1", "date2"],  # the model must send both dates
                "additionalProperties": False,  # don't invent inputs
            },
        },
    },
]

TOOL_FUNCTIONS = { 
    "get_latest_price": get_latest_price,
    "get_price_on": get_price_on,
    "compare_prices": compare_prices,  # links the name the model sends to your function
}