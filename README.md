# Personal Finance Agent (starting with gold)

A personal AI agent for money decisions, built from scratch in Python with no agent frameworks. It starts with gold in the UAE and will grow into a broader personal finance agent.

> **Status: work in progress.** Today it is a terminal agent that answers questions about 24K gold prices in AED using historical data (2017–2026). These are world prices converted to AED, so UAE shop prices are higher. Next: the live global gold price in AED, then a daily Telegram brief. See the [Roadmap](#roadmap).

## Vision

1. **Gold agent (now):** tracks UAE gold prices, explains the market in plain words, and alerts me when my own buy rules are met.
2. **Personal finance agent (later):** expands to stocks and other assets, still using the same core and the same rules.
3. **Personal by design:** it is meant to know its user: their goals, their rules, and what they want it to do. The user decides; the agent does the legwork.
4. **Maybe one day:** a free, public personal finance agent that anyone can set up with their own goals and rules.

## Why from scratch

Agent frameworks hide the parts that matter most here. Writing the loop, memory and tools by hand means I understand and control every step. That control matters for an agent that deals with money and is built around one person's needs.

## What it does now

- **Chats in the terminal and remembers the conversation.** The model keeps no memory itself, so the code resends the full message history with every request.
- **Decides on its own when to use a tool.** "Hi" gets a plain reply; "what's the gold price?" triggers a tool call.
- **Tools:**
  - `get_latest_price`: the most recent 24K price in AED per gram
  - `get_price_on(date)`: the price on a specific day
  - `compare_prices(date1, date2)`: the change between two dates, in AED and %
- **Code calculates, the model explains.** Price lookups and comparisons happen in Python, and the model is instructed to use those tools instead of working numbers out itself, because a model can sound confident and still be wrong.
- **Recovers from its own mistakes.** If the model sends bad tool inputs, the error goes back to it as the tool result instead of crashing the program, and it retries.
- **Can't loop forever.** The agent loop stops after a set number of steps.

## Example

```
you> compare the price between 2026-11-06 and 2026-11-05
   [tool] compare_prices({'date1': '2026-11-05', 'date2': '2026-11-06'})
ai> - **2026-11-05:** 482.22 AED per gram
- **2026-11-06:** 480.41 AED per gram

The price fell by **1.81 AED per gram** (**-0.38 %**) from 5 Nov to 6 Nov.
```

Here the model chose the comparison tool and put the dates in order. Python calculated the change, and the model wrote the answer.

## How it works

```
user message
    │
    ▼
send history + tool list to the model ──► model replies with text? ──► show the answer
    ▲                                         │
    │                                         └─ model asks for a tool
    │                                                  │
    └──── add the tool result to the history ◄── Python runs the tool
                                                (errors are returned, never raised)
```

## Tech

- Python
- [Groq API](https://console.groq.com) with `openai/gpt-oss-120b`, using tool (function) calling
- No agent framework: the agent loop is written by hand to understand each step

## Run it

```bash
git clone https://github.com/AlaaShammout03/personal-finance-agent.git
cd personal-finance-agent
pip install -r requirements.txt
```

Create a `.env` file in the project folder with your Groq API key (free at console.groq.com):

```
GROQ_API_KEY=your-key
```

Add a `gold_prices.csv` file to the `data/` folder with at least the columns `date` (YYYY-MM-DD) and `price_24k_aed_per_gram`, then run:

```bash
python src/main.py
```

## Roadmap

- [x] Chat with memory
- [x] Tool calling with error recovery
- [x] Project structure: config, prompts and secrets kept separate from the code
- [ ] Live global 24K gold price, converted to AED
- [ ] Rule-based buy alerts: 5% / 10% below the 90-day high, plus a 4-month deadline (plain Python, no AI)
- [ ] Daily 10 AM (UAE time) Telegram brief in short, simple English
- [ ] Scheduled runs and a database for price history
- [ ] Automated checks (evals) on the agent's answers
- [ ] Backtest of the buy rules against monthly buying
- [ ] Wider gold coverage: other karats, world spot price, market news
- [ ] Long-term memory of the user's goals, rules and preferences
- [ ] Stocks and other assets
- [ ] Multi-user setup so others can run their own personal agent

## Design principles

1. **Code decides, the AI explains.** Buy rules and calculations are deterministic Python.
2. **Never trust tool inputs from the model.** Validate them, and return errors to the model so it can fix them.
3. **Secrets stay out of the code.** API keys come from environment variables only.
4. **Not financial advice.** The agent never predicts prices and never buys anything; the decision is always mine.