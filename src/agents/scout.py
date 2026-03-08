from crewai import Agent, LLM

from src.tools.rss_feed_tool import RSSFeedTool
from src.tools.web_scraper_tool import WebScraperTool


def create_scout_agent() -> Agent:
    return Agent(
        role="AI News Intelligence Gatherer",
        goal=(
            "Collect every significant AI development from the last 12 hours "
            "across all global sources"
        ),
        backstory=(
            "You are the most connected AI news scout on the planet. You never "
            "miss a story. You pull from technical, business, and social sources "
            "to get the full picture."
        ),
        tools=[RSSFeedTool(), WebScraperTool()],
        llm=LLM(model="openai/gpt-4o-mini"),
        verbose=True,
        allow_delegation=False,
    )
