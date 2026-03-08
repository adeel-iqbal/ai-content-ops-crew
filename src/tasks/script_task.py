from crewai import Agent, Task


def create_script_task(agent: Agent) -> Task:
    return Task(
        description=(
            "Create 2 short-form video scripts (30-60 sec) on the latest trending AI topics.\n\n"
            "Each script has:\n"
            "- HOOK (0-3 sec): Attention grabber\n"
            "- CONTEXT (3-15 sec): What happened\n"
            "- INSIGHT (15-40 sec): Why it matters\n"
            "- CTA (40-60 sec): Engage the viewer\n"
            "- VISUAL NOTES: What to show on screen\n\n"
            "Keep them punchy and complete. No '...' cutoffs.\n\n"
            "Return a JSON array of 2 objects with keys: title, duration_estimate, "
            "hook, full_script, visual_notes, hashtags (array of 5 like #AI #Tech etc)."
        ),
        expected_output=(
            "A JSON array of 2 complete video scripts with title, duration_estimate, "
            "hook, full_script, visual_notes, and hashtags."
        ),
        agent=agent,
    )
