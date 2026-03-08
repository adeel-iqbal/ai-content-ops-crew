import json
import os
import smtplib
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from crewai.tools import BaseTool

# All styles use solid hex colors — no rgba(), no gradients, no box-shadow.
# This ensures identical rendering in Yahoo Mail, Gmail, Outlook, etc.


def _build_trend_card(item):
    tag = item.get("tag", "TRENDING").upper()
    if tag == "RISING":
        bg = "#1a0f1e"
        border = "#3b1a3b"
        color = "#f472b6"
    else:
        bg = "#1a1525"
        border = "#2d1f5e"
        color = "#a78bfa"
    return (
        f'<table width="100%" cellspacing="0" cellpadding="0" style="margin-bottom:10px;">'
        f'<tr><td style="background-color:{bg}; border:1px solid {border}; border-radius:12px; padding:16px 18px;">'
        f'<p style="margin:0 0 2px; font-size:10px; color:{color}; font-weight:700; letter-spacing:1px; text-transform:uppercase;">{tag}</p>'
        f'<p style="margin:0 0 6px; font-size:16px; color:#ffffff; font-weight:700;">{item["title"]}</p>'
        f'<p style="margin:0 0 6px; font-size:13px; color:#999999; line-height:1.5;">{item["reasoning"]}</p>'
        f'<p style="margin:0; font-size:12px;"><a href="{item["url"]}" style="color:{color}; text-decoration:none;">{item["source"]}</a></p>'
        f'</td></tr></table>'
    )


def _build_tool_card(item):
    return (
        f'<table width="100%" cellspacing="0" cellpadding="0" style="margin-bottom:10px;">'
        f'<tr><td style="background-color:#1a1a2e; border:1px solid #252540; border-radius:12px; padding:14px 18px;">'
        f'<p style="margin:0 0 4px; font-size:15px; color:#ffffff; font-weight:700;">{item["title"]}</p>'
        f'<p style="margin:0 0 4px; font-size:13px; color:#999999; line-height:1.5;">{item["summary"]}</p>'
        f'<p style="margin:0; font-size:12px;"><a href="{item["url"]}" style="color:#a78bfa; text-decoration:none;">{item["source"]}</a></p>'
        f'</td></tr></table>'
    )


def _build_story_card(item):
    return (
        f'<table width="100%" cellspacing="0" cellpadding="0" style="margin-bottom:8px;">'
        f'<tr><td style="background-color:#1a1a2e; border:1px solid #252540; border-radius:12px; padding:14px 18px;">'
        f'<p style="margin:0 0 4px; font-size:15px; color:#ffffff; font-weight:700;">{item["title"]}</p>'
        f'<p style="margin:0; font-size:13px; color:#999999;">{item["summary"]} '
        f'<a href="{item["url"]}" style="color:#60a5fa; text-decoration:none;">{item["source"]}</a></p>'
        f'</td></tr></table>'
    )


def _build_blog_card(item):
    paragraphs = ""
    raw = item.get("paragraphs", [])
    next_label = None  # tracks if previous line was a standalone heading
    for p in raw:
        clean = p.lstrip("#").strip()
        low = clean.lower()
        # Standalone heading line — remember it for the next paragraph
        if low in ("why this matters", "what's next", "whats next"):
            if "why" in low:
                next_label = "Why This Matters:"
            else:
                next_label = "What's Next:"
            continue
        # Heading with text on same line (e.g. "Why This Matters: ...")
        if low.startswith("why this matters"):
            text = clean.split(":", 1)[1].strip() if ":" in clean else clean
            paragraphs += f'<p style="margin:0 0 8px; font-size:13px; color:#999999; line-height:1.7;"><strong style="color:#34d399;">Why This Matters:</strong> {text}</p>'
            next_label = None
            continue
        if (low.startswith("what") and "next" in low) or low.startswith("whats next"):
            text = clean.split(":", 1)[1].strip() if ":" in clean else clean
            paragraphs += f'<p style="margin:0 0 8px; font-size:13px; color:#999999; line-height:1.7;"><strong style="color:#34d399;">What\'s Next:</strong> {text}</p>'
            next_label = None
            continue
        # Normal paragraph — but apply green label if previous was a standalone heading
        if next_label:
            paragraphs += f'<p style="margin:0 0 8px; font-size:13px; color:#999999; line-height:1.7;"><strong style="color:#34d399;">{next_label}</strong> {clean}</p>'
            next_label = None
        else:
            paragraphs += f'<p style="margin:0 0 8px; font-size:13px; color:#999999; line-height:1.7;">{clean}</p>'
    hashtags = " ".join(item.get("hashtags", []))
    return (
        f'<table width="100%" cellspacing="0" cellpadding="0" style="margin-bottom:10px;">'
        f'<tr><td style="background-color:#111a1a; border:1px solid #1a3030; border-radius:12px; padding:20px 20px;">'
        f'<h3 style="margin:0 0 10px; color:#ffffff; font-size:18px; font-weight:700;">{item["headline"]}</h3>'
        f'{paragraphs}'
        f'<p style="margin:0; font-size:12px; color:#7c3aed; font-weight:600;">{hashtags}</p>'
        f'</td></tr></table>'
    )


def _build_script_card(item):
    return (
        f'<table width="100%" cellspacing="0" cellpadding="0" style="margin-bottom:10px;">'
        f'<tr><td style="background-color:#1a1510; border:1px solid #302510; border-radius:12px; padding:18px 20px;">'
        f'<p style="margin:0 0 4px; font-size:15px; color:#ffffff; font-weight:700;">{item["title"]}</p>'
        f'<p style="margin:0 0 8px; font-size:12px; color:#666666;">~{item.get("duration", "45")} seconds</p>'
        f'<p style="margin:0 0 6px; font-size:13px; color:#fb923c; font-weight:700;">HOOK: &quot;{item["hook"]}&quot;</p>'
        f'<p style="margin:0 0 6px; font-size:13px; color:#999999; line-height:1.6;">{item["script"]}</p>'
        f'<p style="margin:0 0 6px; font-size:12px; color:#666666;"><strong style="color:#999999;">Visual:</strong> {item.get("visual", "")}</p>'
        f'<p style="margin:0; font-size:12px; color:#7c3aed; font-weight:600;">{" ".join(item.get("hashtags", []))}</p>'
        f'</td></tr></table>'
    )


def _build_source_links(items):
    links = ""
    for i, item in enumerate(items, 1):
        links += f'{i}. <a href="{item["url"]}" style="color:#818cf8; text-decoration:none;">{item["title"]} &mdash; {item["source"]}</a><br>'
    return f'<p style="margin:0; font-size:13px; color:#888888; line-height:2;">{links}</p>'


class EmailSenderTool(BaseTool):
    name: str = "Email Sender"
    description: str = (
        "Sends the newsletter email. Pass a JSON string with these keys:\n"
        "- top_trends: [{title, tag, reasoning, source, url}]\n"
        "- latest_tools: [{title, summary, source, url}]\n"
        "- top_stories: [{title, summary, source, url}]\n"
        "- blog_articles: [{headline, paragraphs (array of strings), hashtags (array)}]\n"
        "- video_scripts: [{title, duration, hook, script, visual, hashtags (array)}]\n"
        "- source_links: [{title, source, url}]"
    )

    def _run(self, json_data: str) -> str:
        yahoo_email = os.getenv("YAHOO_EMAIL")
        yahoo_password = os.getenv("YAHOO_APP_PASSWORD")
        recipient = os.getenv("EMAIL_RECIPIENT")

        if not all([yahoo_email, yahoo_password, recipient]):
            return "ERROR: Missing email credentials in .env"

        try:
            data = json.loads(json_data)
        except json.JSONDecodeError as e:
            return f"ERROR: Invalid JSON — {str(e)}"

        # Load template
        template_path = os.path.join(
            os.path.dirname(__file__), "..", "templates", "email_template.html"
        )
        with open(template_path, "r") as f:
            html = f.read()

        # Inject date
        today = datetime.now().strftime("%B %d, %Y")
        html = html.replace("{{DATE}}", today)

        # Build sections
        trends_html = "".join(_build_trend_card(t) for t in data.get("top_trends", []))
        tools_html = "".join(_build_tool_card(t) for t in data.get("latest_tools", []))
        stories_html = "".join(_build_story_card(s) for s in data.get("top_stories", []))
        blogs_html = "".join(_build_blog_card(b) for b in data.get("blog_articles", []))
        scripts_html = "".join(_build_script_card(s) for s in data.get("video_scripts", []))
        sources_html = _build_source_links(data.get("source_links", []))

        html = html.replace("{{TOP_TRENDS}}", trends_html)
        html = html.replace("{{LATEST_TOOLS}}", tools_html)
        html = html.replace("{{TOP_STORIES}}", stories_html)
        html = html.replace("{{BLOG_ARTICLES}}", blogs_html)
        html = html.replace("{{VIDEO_SCRIPTS}}", scripts_html)
        html = html.replace("{{SOURCE_LINKS}}", sources_html)

        # Send email
        msg = MIMEMultipart("alternative")
        msg["Subject"] = f"The AI Drop - {today}"
        msg["From"] = yahoo_email
        msg["To"] = recipient

        plain_text = "Your AI Content Ops Daily Briefing is ready. View in an HTML-compatible client."
        msg.attach(MIMEText(plain_text, "plain"))
        msg.attach(MIMEText(html, "html"))

        try:
            with smtplib.SMTP("smtp.mail.yahoo.com", 587) as server:
                server.starttls()
                server.login(yahoo_email, yahoo_password)
                server.sendmail(yahoo_email, recipient, msg.as_string())
            return "SUCCESS: Email sent to " + recipient
        except Exception as e:
            return f"ERROR sending email: {str(e)}"
