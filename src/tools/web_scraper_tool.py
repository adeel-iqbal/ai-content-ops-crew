import json
import os

import requests
import yaml
from bs4 import BeautifulSoup
from crewai.tools import BaseTool


class WebScraperTool(BaseTool):
    name: str = "Web Scraper"
    description: str = (
        "Scrapes web pages defined in sources.yaml (HackerNews, ProductHunt, "
        "GitHub Trending) and returns a JSON list of story titles and URLs."
    )

    def _run(self, query: str = "") -> str:
        config_path = os.path.join(
            os.path.dirname(__file__), "..", "config", "sources.yaml"
        )
        with open(config_path, "r") as f:
            sources = yaml.safe_load(f)

        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            )
        }

        stories = []
        for target in sources.get("scrape_targets", []):
            try:
                resp = requests.get(target["url"], headers=headers, timeout=15)
                resp.raise_for_status()
                soup = BeautifulSoup(resp.text, "html.parser")

                selector = target.get("selector", "a")
                links = soup.select(selector)[:15]

                for link in links:
                    title = link.get_text(strip=True)
                    href = link.get("href", "")

                    if href and not href.startswith("http"):
                        base = target["url"].rstrip("/")
                        href = f"{base}{href}" if href.startswith("/") else f"{base}/{href}"

                    if title and len(title) > 5:
                        stories.append(
                            {
                                "title": title,
                                "source": target["name"],
                                "url": href,
                                "summary": "",
                                "timestamp": "",
                                "category_hint": "AI",
                            }
                        )
            except Exception as e:
                stories.append(
                    {
                        "title": f"Error scraping {target['name']}",
                        "source": target["name"],
                        "url": target["url"],
                        "summary": str(e),
                        "timestamp": "",
                        "category_hint": "error",
                    }
                )

        return json.dumps(stories, indent=2, default=str)
