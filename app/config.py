# config.py

import os
from dotenv import load_dotenv

# load .env file variables
load_dotenv()

# get Tavily API key from environment
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

# get Groq API key
GROQ_API_KEY = os.getenv("GROQ_API_KEY")