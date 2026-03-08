from crewai import Agent, LLM


def create_blog_writer_agent() -> Agent:
    return Agent(
        role="Deep-Dive AI Content Writer",
        goal=(
            "Produce 2-3 publication-ready blog articles from the top curated stories"
        ),
        backstory=(
            "You write like the best AI journalists -- clear, insightful, "
            "opinionated but fair. Your articles make readers feel smarter. "
            "You write in English for a global audience."
        ),
        llm=LLM(model="openai/gpt-4o-mini"),
        verbose=True,
        allow_delegation=False,
    )
