from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os
import re
from urllib.parse import urlsplit, urlunsplit
from dotenv import load_dotenv

load_dotenv()

tavily = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


# Tool 1: Tavily Web Search
@tool
def web_search(query: str) -> str:
    """Search the web for recent and reliable information.
    Returns titles, URLs and snippets."""

    try:
        results = tavily.search(
            query=query,
            max_results=5
        )

        out = []

        for r in results["results"]:
            out.append(
                f"Title: {r['title']}\n"
                f"URL: {r['url']}\n"
                f"Snippet: {r['content'][:300]}\n"
            )

        return "\n----\n".join(out)

    except Exception as e:
        return f"Search error: {e}"


# Tool 2: BeautifulSoup Web Scraping
@tool
def scrape_url(url: str) -> str:
    """Scrape website content using BeautifulSoup."""

    try:
        response = requests.get(
            url,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=15
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        for tag in soup(["script", "style", "nav", "footer", "header"]):
            tag.decompose()

        content = soup.get_text(
            separator="\n",
            strip=True
        )

        return content[:6000] if content else "No content found."

    except requests.exceptions.RequestException as e:
        return f"Website error: {e}"

    except Exception as e:
        return f"Scraping error: {e}"


# ---------- Helpers used by the pipeline (not agent tools) ----------

SEARCH_URL = re.compile(r"^URL: (\S+)", re.M)
SKIP_EXTENSIONS = (".pdf", ".zip", ".png", ".jpg", ".jpeg", ".gif", ".mp4", ".mp3")
SKIP_DOMAINS = ("youtube.com", "youtu.be")
FAILURES = ("Search error:", "Website error:", "Scraping error:", "No content found.")


def normalize_url(url: str) -> str:
    """Key used to spot the same page twice (case, fragment, tracking, trailing slash)."""
    parts = urlsplit(url.strip())
    query = "&".join(
        q for q in parts.query.split("&") if q and not q.lower().startswith(("utm_", "fbclid", "gclid"))
    )
    path = parts.path.rstrip("/")
    return urlunsplit((parts.scheme.lower(), parts.netloc.lower().removeprefix("www."), path, query, ""))


def pick_urls(search_outputs: list, limit: int = 3) -> list:
    """First `limit` distinct, readable pages from the web_search results, in ranked order."""
    chosen, seen = [], set()

    for text in search_outputs:
        for url in SEARCH_URL.findall(text):
            key = normalize_url(url)
            host = urlsplit(url).netloc.lower().removeprefix("www.")

            if key in seen or key.lower().endswith(SKIP_EXTENSIONS):
                continue
            if host.endswith(SKIP_DOMAINS):
                continue

            seen.add(key)
            chosen.append(url)

            if len(chosen) == limit:
                return chosen

    return chosen


def page_failed(text: str) -> bool:
    return not text or text.startswith(FAILURES)


# Testing tools only when running this file directly
if __name__ == "__main__":

    print("Testing Tavily Search...")

    print(web_search.invoke({
        "query": "Latest Generative AI news"
    }))

    print("\nTesting BeautifulSoup Scraping...")

    print(scrape_url.invoke({
        "url": "https://en.wikipedia.org/wiki/Artificial_intelligence"
    }))