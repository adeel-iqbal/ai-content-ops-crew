from crewai import Agent, Task


def create_curator_task(agent: Agent) -> Task:
    return Task(
        description=(
            "Take the raw list of AI stories from the Scout and perform editorial curation:\n\n"
            "1. DEDUPLICATE: Remove stories covering the same event from different sources.\n"
            "2. CATEGORIZE each story into one of these categories:\n"
            "   - New Tools & Products\n"
            "   - Model Releases & Updates\n"
            "   - Research Breakthroughs\n"
            "   - Industry Moves (funding, acquisitions, partnerships)\n"
            "   - Open Source Drops\n"
            "   - Policy & Regulation\n"
            "3. SCORE each story using: Recency (40%) + Impact (30%) + Novelty (30%)\n"
            "   Score on a scale of 1-100.\n"
            "4. RANK and select the top 8-10 most impactful stories.\n\n"
            "CRITICAL: Write a complete one_line_summary for each story (1-2 full sentences). "
            "NEVER cut off a summary with '...' or leave it incomplete.\n\n"
            "Return a JSON array of the top stories."
        ),
        expected_output=(
            "A JSON array of 8-10 curated story objects, each with keys: rank, title, "
            "category, score, source, url, one_line_summary. Ordered by rank."
        ),
        agent=agent,
    )
