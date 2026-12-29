# Config: loads the secrets (.env), settings and prompt once, so other files can import them.

import os # reads environment variables
from pathlib import Path # builds file paths that work on Windows and Linux
import yaml # reads .yaml files
from dotenv import load_dotenv  # reads the .env file

ROOT = Path(__file__).resolve().parent.parent # __file__ = this file; first .parent = src/; second = the project folder
load_dotenv(ROOT / ".env") # puts GROQ_API_KEY into the environment; "/" joins parts of a path

with open(ROOT / "config" / "settings.yaml", encoding="utf-8") as f:  # open the file; "with" closes it for you
    SETTINGS = yaml.safe_load(f) # turns the YAML into a dict: SETTINGS["model"], SETTINGS["max_steps"]

SYSTEM_PROMPT = (ROOT / "prompts" / "system.md").read_text(encoding="utf-8")  # the whole prompt file as one string
GROQ_API_KEY = os.environ["GROQ_API_KEY"]# works because load_dotenv ran first
DATA_DIR = ROOT / "data" # the data folder, so tools.py can find the CSV