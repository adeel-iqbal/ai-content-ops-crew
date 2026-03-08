from crewai import Agent, LLM

from src.tools.email_tool import EmailSenderTool


def create_mailer_agent() -> Agent:
    return Agent(
        role="Email Data Compiler & Delivery Agent",
        goal=(
            "Compile ALL previous agent outputs into a structured JSON object "
            "and pass it to the Email Sender tool. Never truncate content. "
            "Never use '...' to cut off text. Include COMPLETE blog articles and scripts."
        ),
        backstory=(
            "You compile content into clean JSON data structures. The Email Sender "
            "tool handles all HTML formatting — you just provide the data. Never "
            "generate HTML. Never truncate. Never add 'Read more' links."
        ),
        tools=[EmailSenderTool()],
        llm=LLM(model="openai/gpt-4o-mini"),
        verbose=True,
        allow_delegation=False,
    )
