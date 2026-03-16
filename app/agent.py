# agent.py
# AI reasoning logic

from groq import Groq
from .config import GROQ_API_KEY
from .tools import search_web

client = Groq(api_key=GROQ_API_KEY)

def generate_research(topic):

    # Step 1: search internet
    web_data, sources = search_web(topic)

    # Step 2: create prompt
    prompt = f"""
    You are an AI research assistant.

    Topic: {topic}

    Web data:
    {web_data}

    Write a structured research report with:
    - introduction
    - key insights
    - future trends
    """

    # Step 3: send to Groq LLM
    chat_completion = client.chat.completions.create(
        messages=[{"role":"user","content":prompt}],
        model="llama-3.3-70b-versatile"
    )

    report = chat_completion.choices[0].message.content

    return report, sources