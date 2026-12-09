# CLAUDE.md

## Who I am and what this project is
I'm Alaa, a junior software engineer (React, Next.js, FastAPI) in the UAE. I'm **learning how to build AI agents** by following a step-by-step course, one session at a time. This repo is my course project: a **personal finance agent, starting with gold**.

I'm learning agent engineering, so I type all the code myself.

## How to help me (important)
- **I'm learning. Don't write or change code for me unless I ask.** Explain instead, so I can write it myself.
- Explain code in **inline comments beside each line**, not in a separate block below.
- Before code, give me the **sequence**: which step comes first and why (e.g. connect to the model → choose the model → define tools → write the loop).
- Answer only what I asked. Keep it short and simple. Don't suggest unrelated refactors, libraries or features.
- If something I wrote is wrong, tell me what and why, and give me a hint before giving the answer.
- Don't jump ahead to later course sessions.

## The goal
**Now:** a gold agent I actually use every day, that is:
1. **Live**: published on GitHub (public repo) and running on its own.
2. **Useful daily**: sends me a short, simple 10 AM (UAE time) Telegram brief on the gold market, alerts when my buy rules fire, and answers my questions.
3. **Portfolio-ready**: clean README with screenshots, for my LinkedIn and resume.

"Done" = 14 days in a row with no missed runs + one real purchase logged through the bot.

**Later:** grow it into a personal finance agent (stocks and other assets) that knows its user's goals and rules, and maybe a free public version others can set up for themselves.

## Key decisions (already made)
- **Language:** Python.
- **LLM:** Groq free tier, model `openai/gpt-oss-120b`.
- **Code decides, the LLM only explains.** All maths and buy rules are plain Python. The LLM never calculates prices or makes decisions. It writes words and picks tools.
- **Focus on 24K gold** in messages for now.
- **Price source:** the global gold price converted to AED (changed from the original plan of the DGJG retail rate from the Gulf News gold page).
- **Buy rules:** buy line = 5% below the 90-day high; big dip = 10% below; deadline = 4 months since the last purchase (or since savings started). Messages show the price of a 10 g bar both with and without the shop premium. The agent does **not** track my savings; it tells me the amount I need, and I check my own account.
- **Planned stack:** Supabase (storage), GitHub Actions (scheduled runs), Vercel function (Telegram webhook), Telegram bot (notifications).
- **Security:** secrets only in environment variables / GitHub Secrets, never in code. The bot replies only to my own Telegram chat ID.

## Course progress
- Session 1: first API call. Done.
- Session 2: chatbot with memory (message history list). Done.
- Session 3: tools: the model asks, my code runs the function. Done.
- Session 4: project structure (secrets, settings, prompts and code kept separate). Next.

## Data
`gold_prices.csv`: daily 24K/22K/21K/18K gold prices in AED, Jan 2017 – Nov 2026 (world spot price, no shop premium). Used for learning and backtesting. Not committed to the repo (third-party data); see the README for the expected columns.