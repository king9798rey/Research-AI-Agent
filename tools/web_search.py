
import os
import requests
from dotenv import load_dotenv

load_dotenv()

TAVILY_URL = "https://api.tavily.com/search"


def web_search(
    query: str,
    max_results: int = 5,
    topic: str = "general",
    time_range: str = None
):

    if not query or not query.strip():
        raise ValueError("Search query cannot be empty")

    api_key = os.getenv("TAVILY_API_KEY")

    if not api_key:
        raise ValueError("TAVILY_API_KEY is missing")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "query": query,
        "search_depth": "basic",
        "max_results": max_results,
        "topic": topic
    }

    if time_range:
        payload["time_range"] = time_range

    try:
        response = requests.post(
            TAVILY_URL,
            headers=headers,
            json=payload,
            timeout=30
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as error:
        raise RuntimeError(
            f"Tavily search failed: {error}"
        ) from error
