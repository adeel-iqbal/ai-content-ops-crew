import json
import os
from datetime import datetime, timezone

import feedparser
import yaml
from crewai.tools import BaseTool


class RSSFeedTool(BaseTool):
    name: str = "RSS Feed Parser"
    description: str = (
        "Parses all RSS feeds defined in sources.yaml and returns a JSON list of "
        "recent AI news stories with title, source, url, summary, and timestamp."
    )

    def _run(self, query: str = "") -> str:
        config_path = os.path.join(
            os.path.dirname(__file__), "..", "config", "sources.yaml"
        )
        with open(config_path, "r") as f:
            sources = yaml.safe_load(f)

        stories = []
        for feed_info in sources.get("rss_feeds", []):
            try:
                feed = feedparser.parse(feed_info["url"])
                for entry in feed.entries[:5]:
                    published = ""
                    if hasattr(entry, "published"):
                        published = entry.published
                    elif hasattr(entry, "updated"):
                        published = entry.updated

                    summary = ""
                    if hasattr(entry, "summary"):
                        summary = entry.summary[:300]
                    elif hasattr(entry, "description"):
                        summary = entry.description[:300]

                    stories.append(
                        {
                            "title": entry.get("title", "No title"),
                            "source": feed_info["name"],
                            "url": entry.get("link", ""),
                            "summary": summary,
                            "timestamp": published,
                            "category_hint": "AI",
                        }
                    )
            except Exception as e:
                stories.append(
                    {
                        "title": f"Error fetching {feed_info['name']}",
                        "source": feed_info["name"],
                        "url": feed_info["url"],
                        "summary": str(e),
                        "timestamp": datetime.now(timezone.utc).isoformat(),
                        "category_hint": "error",
                    }
                )

        return json.dumps(stories, indent=2, default=str)
