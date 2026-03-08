from crewai import Agent, Task


def create_blog_task(agent: Agent) -> Task:
    return Task(
        description=(
            "Write 2 blog articles based on the hottest RISING or TRENDING stories.\n\n"
            "Each article:\n"
            "- 300-500 words (normal length, not too long)\n"
            "- Strong headline\n"
            "- Opening hook\n"
            "- 'Why This Matters' section\n"
            "- 'What's Next' prediction\n"
            "- Conversational, authoritative tone\n"
            "- Must be COMPLETE -- no '...' cutoffs, no placeholders\n"
            "- Every article ends with a proper conclusion\n\n"
            "Return a JSON array of 2 objects with keys: headline, meta_description, "
            "body (Markdown), hashtags (array of 5 relevant hashtags like #AI #OpenAI etc)."
        ),
        expected_output=(
            "A JSON array of 2 complete blog articles with headline, meta_description, "
            "body, and hashtags."
        ),
        agent=agent,
    )
