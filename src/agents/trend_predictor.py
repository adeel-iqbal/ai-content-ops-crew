from crewai import Agent, LLM


def create_trend_predictor_agent() -> Agent:
    return Agent(
        role="AI Trend Analyst & Signal Detector",
        goal=(
            "Identify which curated stories represent rising momentum vs "
            "already-peaked topics"
        ),
        backstory=(
            "You're the analyst who spotted ChatGPT's rise before it went "
            "mainstream. You read velocity of mentions, cross-source correlation, "
            "and community excitement to detect breakout signals."
        ),
        llm=LLM(model="openai/gpt-4o-mini"),
        verbose=True,
        allow_delegation=False,
    )
