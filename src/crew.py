from crewai import Crew, Process

from src.agents import (
    create_blog_writer_agent,
    create_curator_agent,
    create_mailer_agent,
    create_scout_agent,
    create_script_writer_agent,
    create_trend_predictor_agent,
)
from src.tasks import (
    create_blog_task,
    create_curator_task,
    create_mail_task,
    create_scout_task,
    create_script_task,
    create_trend_task,
)


def build_crew() -> Crew:
    # Create agents
    scout = create_scout_agent()
    curator = create_curator_agent()
    trend_predictor = create_trend_predictor_agent()
    blog_writer = create_blog_writer_agent()
    script_writer = create_script_writer_agent()
    mailer = create_mailer_agent()

    # Create tasks
    scout_task = create_scout_task(scout)
    curator_task = create_curator_task(curator)
    trend_task = create_trend_task(trend_predictor)
    blog_task = create_blog_task(blog_writer)
    script_task = create_script_task(script_writer)
    mail_task = create_mail_task(mailer)

    # Build crew with sequential process
    crew = Crew(
        agents=[scout, curator, trend_predictor, blog_writer, script_writer, mailer],
        tasks=[scout_task, curator_task, trend_task, blog_task, script_task, mail_task],
        process=Process.sequential,
        verbose=True,
    )

    return crew
