from crewai import Agent, Task


def create_trend_task(agent: Agent) -> Task:
    return Task(
        description=(
            "Analyze the curated top stories and add trend signals to each one.\n\n"
            "For each story, determine its trend status:\n"
            "- RISING: Gaining unusual momentum, early stage\n"
            "- TRENDING: Actively hot right now, wide coverage\n"
            "- STANDARD: Important news but not a trend signal\n\n"
            "Add a trend_tag and trend_reasoning (1-2 complete sentences) to each story.\n\n"
            "CRITICAL: Write complete sentences for trend_reasoning. "
            "NEVER use '...' or cut off text mid-sentence.\n\n"
            "Return the complete list with trend data added."
        ),
        expected_output=(
            "A JSON array of the curated stories, each now including: rank, title, "
            "category, score, source, url, one_line_summary, trend_tag, trend_reasoning."
        ),
        agent=agent,
    )
