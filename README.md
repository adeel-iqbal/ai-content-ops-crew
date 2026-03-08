# 🤖 AI Content Ops Crew

A fully automated multi-agent system that scans the AI landscape, curates the top stories, predicts trends, writes blog articles and short-form video scripts, then delivers everything as a glassmorphism dark newsletter straight to your inbox. Run it from the terminal or trigger it from Discord.

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)
![CrewAI](https://img.shields.io/badge/CrewAI-1.9.x-purple)
![GPT-4o-mini](https://img.shields.io/badge/LLM-GPT--4o--mini-green?logo=openai&logoColor=white)
![Discord](https://img.shields.io/badge/Discord-Bot-5865F2?logo=discord&logoColor=white)

---

## 📸 Screenshots

<table align="center">
  <tr>
    <td><img src="screenshots/1.jpeg" width="220px" /></td>
    <td><img src="screenshots/2.jpeg" width="220px" /></td>
    <td rowspan="2"><img src="screenshots/5.jpeg" width="460px" /></td>
  </tr>
  <tr>
    <td><img src="screenshots/3.jpeg" width="220px" /></td>
    <td><img src="screenshots/4.jpeg" width="220px" /></td>
  </tr>
</table>

---

## ⚙️ How It Works

Six agents run sequentially in a pipeline. Each agent takes the output of the previous one and builds on it.

```
Terminal (python main.py)  or  Discord (!run command)
        │
        ▼
┌─────────────────┐
│  1. The Scout    │  ← Fetches from 8 RSS feeds + scrapes HackerNews, ProductHunt, GitHub
└────────┬────────┘
         ▼
┌─────────────────────┐
│  2. The Curator      │  ← Deduplicates, scores (recency 40% + impact 30% + novelty 30%), ranks top stories
└────────┬────────────┘
         ▼
┌──────────────────────────┐
│  3. The Trend Predictor   │  ← Tags each story as TRENDING, RISING, or STANDARD
└────────┬─────────────────┘
         ▼
    ┌────┴────┐
    ▼         ▼
┌────────┐ ┌──────────┐
│ 4. Blog │ │ 5. Script │
│ Writer  │ │ Writer    │  ← 2 blog articles + 2 Reels/TikTok scripts
└────┬───┘ └────┬─────┘
     └─────┬────┘
           ▼
   ┌──────────────┐
   │  6. Mailer    │  ← Compiles JSON → Python builds HTML → sends via Yahoo SMTP
   └──────────────┘
           │
           ▼
      📧 Your Inbox
```

---

## 📬 What You Get in the Email

| Section | What's Inside | Count |
|---|---|---|
| **Top Trends** | RISING/TRENDING stories with reasoning and source links | 2–3 |
| **Latest Tools & Drops** | New AI tools and products with summaries | Flexible |
| **Top AI Stories** | Top ranked stories with short summaries | 5–10 |
| **Blog Articles** | Full articles with "Why This Matters" and "What's Next" sections | 2 |
| **Reels / TikTok Scripts** | Complete scripts with hooks, visual notes, and hashtags | 2 |
| **All Source Links** | Numbered list of every URL referenced | All |

The email uses a **glassmorphism dark** design with email-safe CSS (solid hex colors only, no rgba/gradients). Works identically in Yahoo Mail, Gmail, and Outlook.

---

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Agent Framework | CrewAI 1.9.x (sequential process) |
| Language | Python 3.12 (via `uv`) |
| LLM | OpenAI GPT-4o-mini |
| RSS Parsing | `feedparser` |
| Web Scraping | `BeautifulSoup4` + `requests` |
| Email Delivery | `smtplib` + Yahoo SMTP |
| Remote Trigger | Discord Bot (`discord.py`) |
| Email Template | Glassmorphism dark HTML |

---

## 📂 Project Structure

```
ai-content-ops-crew/
├── .env                          # API keys, email credentials, Discord config
├── requirements.txt              # Python dependencies
├── BLUEPRINT.md                  # Detailed project blueprint
├── README.md                     # This file
├── main.py                       # Entry point — runs the crew once
├── discord_bot.py                # Discord bot — !run !status !sources !help
├── showcase.html                 # Email preview for portfolio
│
├── src/
│   ├── crew.py                   # CrewAI crew definition
│   ├── agents/
│   │   ├── scout.py              # Agent 1: News gatherer
│   │   ├── curator.py            # Agent 2: Dedup, score, rank
│   │   ├── trend_predictor.py    # Agent 3: Trend tagging
│   │   ├── blog_writer.py        # Agent 4: Blog articles
│   │   ├── script_writer.py      # Agent 5: Video scripts
│   │   └── mailer.py             # Agent 6: JSON compiler + email sender
│   ├── tasks/
│   │   ├── scout_task.py
│   │   ├── curator_task.py
│   │   ├── trend_task.py
│   │   ├── blog_task.py
│   │   ├── script_task.py
│   │   └── mail_task.py
│   ├── tools/
│   │   ├── rss_feed_tool.py      # RSS feed parser (8 feeds)
│   │   ├── web_scraper_tool.py   # Scraper (HackerNews, ProductHunt, GitHub)
│   │   └── email_tool.py         # Builds HTML from JSON + sends via SMTP
│   ├── templates/
│   │   └── email_template.html   # Base HTML email template
│   └── config/
│       └── sources.yaml          # RSS feeds and scrape targets
│
└── screenshots/
    ├── 1.png                     # Email screenshot 1
    ├── 2.png                     # Email screenshot 2
    ├── 3.png                     # Email screenshot 3
    ├── 4.png                     # Email screenshot 4
    └── 5.png                     # Discord bot screenshot
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.12
- OpenAI API key
- Yahoo email with App Password enabled
- Discord bot token (optional, for remote trigger)

### Installation

```bash
# Clone the repo
git clone https://github.com/your-username/ai-content-ops-crew.git
cd ai-content-ops-crew

# Create virtual environment with Python 3.12
uv venv --python 3.12 venv
source venv/bin/activate

# Install dependencies
uv pip install -r requirements.txt
```

### Environment Variables

Create a `.env` file in the root directory:

```env
# OpenAI
OPENAI_API_KEY=sk-...

# Email (Yahoo SMTP)
YAHOO_EMAIL=your-email@yahoo.com
YAHOO_APP_PASSWORD=your-app-password
EMAIL_RECIPIENT=recipient@yahoo.com

# Discord Bot (optional)
DISCORD_BOT_TOKEN=your-bot-token
DISCORD_CHANNEL_ID=your-channel-id
```

### Run

```bash
# Run from terminal
python main.py

# Run Discord bot (manual)
python discord_bot.py

# Run Discord bot always in background (Linux / macOS)
nohup python discord_bot.py > bot.log 2>&1 &

# Run Discord bot always in background (Windows — auto-starts on login)
# Run this once from inside the project folder:
schtasks /create /tn "AI-Content-Bot" /tr "\"%CD%\venv\Scripts\pythonw.exe\" \"%CD%\discord_bot.py\"" /sc ONLOGON /f

# To stop and remove it:
schtasks /delete /tn "AI-Content-Bot" /f
```

---

## 🎮 Discord Bot Commands

| Command | Action |
|---|---|
| `!run` | Triggers the crew, sends email when done |
| `!status` | Shows last run time and result |
| `!sources` | Lists all monitored feeds and scrape targets |
| `!help` | Shows available commands |

---

## 📰 Monitored Sources

**RSS Feeds (8):**
TechCrunch AI, The Verge AI, VentureBeat AI, MIT Technology Review, Ars Technica, The Decoder, ArXiv CS.AI, Wired AI

**Web Scraping (3):**
HackerNews, ProductHunt AI, GitHub Trending

---

## 🧠 Key Design Decisions

- **JSON-driven HTML rendering** — The LLM outputs structured JSON, Python builds the HTML cards. This guarantees the email looks the same every single run, regardless of LLM output variation.
- **Email-safe CSS only** — No `rgba()`, no `linear-gradient`, no `box-shadow`. Every color is a solid hex value so the email renders identically across Yahoo Mail, Gmail, and Outlook.
- **No local file storage** — The email is sent via SMTP and nothing is saved to disk.
- **Sequential pipeline** — Each agent builds on the previous agent's output. Scout → Curator → Trend Predictor → Blog Writer → Script Writer → Mailer.

---

## 👤 Author

**Adeel Iqbal**
📧 adeelmemon096@yahoo.com