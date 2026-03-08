from crewai import Agent, Task


def create_mail_task(agent: Agent) -> Task:
    return Task(
        description=(
            "Compile all previous agent outputs into a JSON structure and send it using the Email Sender tool.\n\n"
            "STRICT RULES:\n"
            "- Output ONLY valid JSON to the tool. No HTML.\n"
            "- NEVER use '...' to cut off text. Complete every sentence.\n"
            "- Blog articles must be FULLY included — every paragraph.\n"
            "- Scripts must be FULLY included — hook, full script, visual notes.\n"
            "- NEVER write 'Read more' links.\n\n"
            "JSON structure to pass to the Email Sender tool:\n"
            "{\n"
            '  "top_trends": [\n'
            '    {"title": "...", "tag": "TRENDING or RISING", "reasoning": "why it is trending", "source": "Source Name", "url": "https://..."}\n'
            "  ],\n"
            '  "latest_tools": [\n'
            '    {"title": "...", "summary": "one line description", "source": "Source Name", "url": "https://..."}\n'
            "  ],\n"
            '  "top_stories": [\n'
            '    {"title": "...", "summary": "one line summary", "source": "Source Name", "url": "https://..."}\n'
            "  ],\n"
            '  "blog_articles": [\n'
            '    {"headline": "...", "paragraphs": ["paragraph 1", "Why This Matters: ...", "Whats Next: ..."], "hashtags": ["#AI", "#Topic"]}\n'
            "  ],\n"
            '  "video_scripts": [\n'
            '    {"title": "...", "duration": "45", "hook": "attention grabber quote", "script": "full script text", "visual": "visual notes", "hashtags": ["#AI", "#Topic"]}\n'
            "  ],\n"
            '  "source_links": [\n'
            '    {"title": "Short title", "source": "Source Name", "url": "https://..."}\n'
            "  ]\n"
            "}\n\n"
            "Pass this JSON string as the argument to the Email Sender tool. The tool handles all HTML formatting and styling."
        ),
        expected_output="Confirmation that the email was sent successfully.",
        agent=agent,
    )
