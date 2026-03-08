from crewai import Agent, Task


def create_scout_task(agent: Agent) -> Task:
    return Task(
        description=(
            "Use the RSS Feed Parser tool to fetch stories from all configured RSS feeds. "
            "Then use the Web Scraper tool to scrape stories from HackerNews, ProductHunt, "
            "and GitHub Trending.\n\n"
            "Focus on stories from the PREVIOUS 24 HOURS. Include the latest AI news, "
            "tool launches, model releases, research, and industry moves.\n\n"
            "For each story provide: title, source, url, summary (1-2 sentences), "
            "timestamp, category_hint (tools, models, research, industry, opensource, policy).\n\n"
            "Return as a JSON array."
        ),
        expected_output=(
            "A JSON array of story objects with: title, source, url, "
            "summary, timestamp, category_hint."
        ),
        agent=agent,
    )
