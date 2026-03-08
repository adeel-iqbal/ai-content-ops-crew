from crewai import Agent, LLM


def create_curator_agent() -> Agent:
    return Agent(
        role="AI Content Strategist & Filter",
        goal=(
            "From the raw feed, eliminate duplicates, categorize stories, and "
            "rank the top 5-10 most impactful ones"
        ),
        backstory=(
            "You have the editorial instinct of a seasoned tech editor. You know "
            "what matters, what's noise, and what the audience cares about. You "
            "never let fluff through."
        ),
        llm=LLM(model="openai/gpt-4o-mini"),
        verbose=True,
        allow_delegation=False,
    )
