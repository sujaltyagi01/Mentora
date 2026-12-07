"""Collects source references from agent messages. No Streamlit code here."""

import re

URL_PATTERN = re.compile(r"https?://[^\s<>\"'`\[\]{}|\\^]+")
SEARCH_ENTRY = re.compile(r"Title: (.*?)\nURL: (\S+)")
TOOL_ERRORS = ("Search error:", "Website error:", "Scraping error:")


def clean_url(url: str) -> str:
    """Remove punctuation that markdown or sentences leave after a URL."""
    url = url.rstrip(".,;:!?*_")
    while url.endswith(")") and url.count(")") > url.count("("):
        url = url[:-1].rstrip(".,;:!?*_")
    return url


def extract_urls(text: str) -> list:
    return list(dict.fromkeys(clean_url(u) for u in URL_PATTERN.findall(text or "")))


class SourceTracker:
    """Records what the tools really returned, not only what the model wrote."""

    def __init__(self):
        self.found = {}       # url -> title, from web_search
        self.read = {}        # url -> True if scraped successfully
        self.warnings = []
        self._pending = {}    # tool_call_id -> url being scraped

    def add(self, message):
        for call in getattr(message, "tool_calls", None) or []:
            if call["name"] == "scrape_url":
                self._pending[call["id"]] = call["args"].get("url", "")

        if message.type != "tool":
            return

        text = str(message.text)
        failed = text.startswith(TOOL_ERRORS)

        if failed:
            self.warnings.append(f"{message.name}: {text[:200]}")

        if message.name == "web_search" and not failed:
            for title, url in SEARCH_ENTRY.findall(text):
                self.found[url] = title.strip()

        if message.name == "scrape_url":
            url = self._pending.pop(message.tool_call_id, "")
            if url:
                ok = not failed and text != "No content found."
                self.read[url] = ok or self.read.get(url, False)

    def mark_read(self, url: str, ok: bool, text: str = ""):
        """Record a page the pipeline scraped directly."""
        self.read[url] = ok or self.read.get(url, False)
        if not ok:
            self.warnings.append(f"scrape_url: {text[:200]}")

    def references(self, report: str) -> list:
        """One row per URL, with flags showing where it came from."""
        cited = extract_urls(report)
        urls = dict.fromkeys([*cited, *self.read, *self.found])

        return [
            {
                "url": url,
                "title": self.found.get(url, url),
                "cited": url in cited,
                "found": url in self.found,
                "read": self.read.get(url),   # True, False (failed) or None
            }
            for url in urls
        ]