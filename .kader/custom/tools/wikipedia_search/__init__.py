"""Wikipedia search custom tool.

Place this directory at:
  project-level:  <project>/.kader/custom/tools/wikipedia_tool/   (always enabled)
  user-level:     ~/.kader/custom/tools/wikipedia_tool/           (enable in settings.json)

The agent.json sibling file controls which agents receive the tool.
"""

from __future__ import annotations

import re
from typing import Any

import requests

from kader.tools.base import BaseTool, ParameterSchema, ToolCategory

_API_TEMPLATE = "https://{lang}.wikipedia.org/w/api.php"
_BASE_TEMPLATE = "https://{lang}.wikipedia.org/wiki/"


class WikipediaSearchTool(BaseTool[str]):
    """Search Wikipedia; return titles, snippets and article URLs."""

    def __init__(self) -> None:
        super().__init__(
            name="wikipedia_search",
            description=(
                "Search Wikipedia. Returns top results as numbered entries with "
                "title, search snippet and the full article URL. Use the returned "
                "URL with web_fetch to read the full article."
            ),
            parameters=[
                ParameterSchema(
                    name="query",
                    type="string",
                    description="Search query",
                    required=True,
                ),
                ParameterSchema(
                    name="limit",
                    type="number",
                    description="Maximum number of results, 1-10 (default 5)",
                    required=False,
                ),
                ParameterSchema(
                    name="language",
                    type="string",
                    description=(
                        "Wikipedia language edition code, e.g. en, de, fr "
                        "(default en)"
                    ),
                    required=False,
                ),
            ],
            category=ToolCategory.UTILITY,
        )

    def execute(self, query: str, limit: int = 5, language: str = "en") -> str:
        lang = (language or "en").strip().lower() or "en"
        try:
            limit = max(1, min(int(limit or 5), 10))
        except (TypeError, ValueError):
            limit = 5

        params = {
            "action": "query",
            "list": "search",
            "srsearch": query,
            "srlimit": str(limit),
            "srprop": "snippet",
            "format": "json",
        }
        try:
            # httpx is blocked by Wikimedia's bot-policy edge; requests works.
            resp = requests.get(
                _API_TEMPLATE.format(lang=lang),
                params=params,
                headers={"User-Agent": "kader-wikipedia-tool/1.0 (kader research harness)"},
                timeout=15,
            )
            resp.raise_for_status()
            data = resp.json()
        except Exception as exc:  # network, HTTP, JSON errors
            return f"Wikipedia search failed: {exc}"

        results = (data.get("query") or {}).get("search") or []
        if not results:
            return f"No Wikipedia results for: {query}"

        base = _BASE_TEMPLATE.format(lang=lang)
        lines = [f"Wikipedia search results for '{query}' ({len(results)}):", ""]
        for i, item in enumerate(results, 1):
            title = str(item.get("title", ""))
            snippet = re.sub(r"<[^>]+>", "", str(item.get("snippet") or "")).strip()
            lines.append(f"{i}. {title}")
            lines.append(f"   {base}{title.replace(' ', '_')}")
            if snippet:
                lines.append(f"   {snippet}")
            lines.append("")
        return "\n".join(lines).rstrip() + "\n"

    async def aexecute(self, query: str, limit: int = 5, language: str = "en") -> str:
        return self.execute(query, limit, language)

    def get_interruption_message(self, **kwargs: Any) -> str:
        return f"execute wikipedia_search: {kwargs.get('query', '')}"
