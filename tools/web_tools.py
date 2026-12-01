
import os
import json

from tavily import TavilyClient
from langchain.tools import tool

# Initialize Tavily
tavily = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


@tool
def search_web(query: str, max_results: int = 5) -> str:
    """
    Search the internet for information about a topic.

    Use this tool to discover relevant websites,
    technical documentation, articles and tutorials.

    Args:
        query: Search query.
        max_results: Maximum number of results.
    """

    response = tavily.search(
        query=query,
        max_results=max_results
    )

    results = []

    for item in response.get("results", []):
        results.append({
            "title": item.get("title"),
            "url": item.get("url"),
            "content": item.get("content"),
            "score": item.get("score")
        })

    return json.dumps(results, indent=2)


@tool
def extract_webpages(urls: list[str]) -> str:
    """
    Extract actual content from webpages.

    Use this tool after web search to read
    relevant articles or technical documentation.

    Args:
        urls: List of webpage URLs to extract.
    """

    # Limit the number of pages per request
    urls = urls[:5]

    response = tavily.extract(
        urls=urls
    )

    results = []

    for item in response.get("results", []):
        results.append({
            "url": item.get("url"),
            "content": (item.get("raw_content") or "")[:10000]
        })

    for item in response.get("failed_results", []):
        results.append({
            "url": item.get("url"),
            "error": item.get("error")
        })

    return json.dumps(results, indent=2)
