# Learning Plan: Building an AI Agent from Scratch

**Project:** a personal finance agent, starting with gold in the UAE
**Last updated:** 22 December 2026

## The goal

Learn how AI agents work by building one by hand, and finish with a gold agent that is live, useful every day, and ready for GitHub, LinkedIn and my resume.

**"Done" means:** for 14 days in a row, the brief arrives or I'm told it failed; a test purchase is logged through the bot; and I can explain what every file does.

## Where I am

| # | Session | What it adds | Status |
|---|---|---|---|
| 1 | First API call | Talk to a model from Python | Done |
| 2 | Chatbot with memory | Message history | Done |
| 3 | Tools | The agent loop | Done |
| 4 | Project structure | Secrets, settings, prompts and code kept apart | Done |
| 5 | Backtest | Test the rules on past prices | **Current** |
| 6 | Live gold price | Real data from the web | Next |
| 7 | Database | Price history that survives between runs | Planned |
| 8 | Validation and buy rules | Decisions made by code | Planned |
| 9 | Telegram alerts | Messages on my phone | Planned |
| 10 | Daily brief | Price and news in simple English | Planned |
| 11 | Scheduling | Runs by itself at 10 AM | Planned |
| 12 | Two-way bot | Ask questions and log purchases | Planned |
| 13 | Evals | Run all the saved checks automatically | Planned |
| 14 | Launch | The 14-day run and final README | Planned |

Sessions 6–14 are a proposed order. They can change as I learn.

**Every session from 4 on:** add a few test questions with their expected results to `evals/cases.json`. Session 13 automates them.

---

## Part 1: The basics

### Session 1: First API call (done)
**Goal:** send a message to a model from Python and print the reply.
**Learned:** API keys, choosing a model, system prompts.

### Session 2: Chatbot with memory (done)
**Goal:** a terminal chat that remembers earlier messages.
**Learned:** the model remembers nothing. My code keeps the list of messages and sends all of it every time, so longer chats cost more tokens. A sliding window limits that.

### Session 3: Tools (done)
**Goal:** let the model ask my code to look up gold prices.
**Learned:**
- The loop: the model asks, my code runs the function, the result goes back, the model answers.
- The model trusts the tool menu, so a wrong menu breaks the agent even when the function is right.
- Never trust the model's inputs. Send errors back so it can correct itself.
- Code calculates; the model only explains.

## Part 2: A real project with real data

### Session 4: Project structure (done)
**Goal:** split one script into a clean project without changing what it does.
- [x] Create `config/`, `prompts/`, `data/` and `src/`
- [x] Move settings to `config/settings.yaml` and the prompt to `prompts/system.md`
- [x] Write `src/config.py`, `tools.py`, `agent.py` and `main.py`
- [x] Test with the Session 3 questions, and save them as the first cases in `evals/cases.json`
- [x] Rename `CLAUDE.md` to `AGENTS.md`, and point a new `CLAUDE.md` to it
- [x] Update the README and push

### Session 5: Backtest (current)
**Goal:** see whether my rules beat simple monthly buying, using 2017–2026 prices.
**Compares:** monthly buying, buying every 4 months, my rules, and a 200-day average rule.
**Will learn:** writing rules as plain functions, simulating purchases day by day, never using future prices, comparing results fairly.
**Finished when:** I have results for several start years and have reviewed my 5% and 10% settings.
- [ ] Write the buy rules as plain Python functions (Session 8 reuses them)
- [ ] Check the results by hand on a few dates
- [ ] Make one clear chart and add it to the README
- [ ] Publish the result on LinkedIn (target: 4 January 2027)

### Session 6: Live gold price
**Goal:** replace the old CSV price with today's global gold price in AED per gram.
**Will learn:** calling a web API, converting units, handling timeouts and failures.
**Finished when:** "what's the gold price?" returns a current price with its date.
- [ ] Choose a free price source
- [ ] Fill the gap after 6 November 2026, where the CSV ends
- [ ] Tell the model today's date, so it understands "yesterday" and "last month"

### Session 7: Database
**Goal:** save every reading in Supabase, so history survives between runs.
**Will learn:** tables, unique keys, avoiding duplicate rows.
**Finished when:** the tools read from the database and a re-run adds no duplicates.

### Session 8: Validation and buy rules
**Goal:** reject bad data, then apply my rules from Session 5 to live prices.
- **Buy line:** 5% below the 90-day high
- **Big dip:** 10% below the 90-day high
- **Deadline:** 4 months since my last purchase, or since I started saving

**Will learn:** sanity checks, unit tests, keeping decisions away from the model.
**Finished when:** every rule has a passing test and a broken price is flagged instead of used.

## Part 3: Useful every day

### Session 9: Telegram alerts
**Goal:** get a message on my phone when a rule fires.
**Will learn:** Telegram bots, and sending each alert once instead of on every run.
**Finished when:** a test alert arrives showing the 10 g bar price with and without the shop premium.

### Session 10: Daily brief
**Goal:** a short brief with today's price, the change, the distance to my buy line, and 2–3 news points with links.
**Will learn:** fetching news, one prompt file per task, stopping the model from inventing facts, and prompt injection (news pages are untrusted text that may contain instructions for my agent).
**Finished when:** every number in the brief comes from my code and every news point links to a fetched article.
- [ ] List trusted sources in `config/sources.md`
- [ ] Test with a fake article that contains instructions, and check the agent ignores them

### Session 11: Scheduling
**Goal:** the brief arrives at 10 AM UAE time with my laptop off.
**Will learn:** GitHub Actions, GitHub Secrets, time zones, run logs, retries.
**Finished when:** it runs on its own for 3 days and each run is logged.
- [ ] Send me a Telegram message when a run fails
- [ ] Add a keep-alive: GitHub pauses schedules in public repos after 60 days without activity

### Session 12: Two-way bot
**Goal:** ask questions in Telegram and log purchases with `/bought`.
**Will learn:** webhooks, storing chat memory in a database, asking for confirmation before saving.
**Finished when:** it replies within seconds, only to my chat ID, and saves a purchase only after I confirm.

## Part 4: Prove it works

### Session 13: Evals
**Goal:** run all the cases I saved in `evals/cases.json` automatically.
**Checks:** 24K only, both prices shown, savings balance never mentioned, short, no invented numbers.
**Finished when:** one command runs every check and shows pass or fail.

### Session 14: Launch
**Goal:** meet the definition of "done" and present the project.
- [ ] 14 days in a row where the brief arrives or I'm told it failed
- [ ] A test purchase logged through the bot
- [ ] I can explain what every file does
- [ ] Final README with screenshots
- [ ] Add it to LinkedIn and my resume

## Later

- Rebuild a small part of the agent with a framework (such as LangGraph), compare it with my own version, and share what I learned
- Long-term memory of my goals, rules and preferences
- Stocks and other assets
- Maybe a free public version that others can set up for themselves

---

## Rules that never change

1. **Code decides, the AI explains.** No maths or decisions by the model.
2. **Secrets stay out of the code.** They live in `.env` and GitHub Secrets.
3. **My savings stay private.** The agent tells me the amount needed; I check my own account.
4. **My purchases stay out of the public repo.** They go in the database.
5. **I type the code myself**, one session at a time, and move on only when I'm done.

## What I still need to provide

- [ ] The shop premium on a 10 g 24K bar (for Session 9)
- [ ] My savings start date (for the deadline rule in Session 8)
