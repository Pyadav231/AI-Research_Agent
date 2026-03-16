# tools.py
# This file handles internet search

from tavily import TavilyClient
from .config import TAVILY_API_KEY

client = TavilyClient(api_key=TAVILY_API_KEY)

def search_web(query):

    response = client.search(
        query=query,
        search_depth="advanced"
    )

    content = []
    sources = []

    # collect content + sources
    for r in response["results"]:
        content.append(r["content"])
        sources.append(r["url"])

    return "\n".join(content), sources