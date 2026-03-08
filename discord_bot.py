import os
import threading
from datetime import datetime

import discord
from dotenv import load_dotenv

load_dotenv()

from main import run_crew

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

ALLOWED_CHANNEL_ID = int(os.getenv("DISCORD_CHANNEL_ID"))
last_run = {"time": None, "status": None}


@client.event
async def on_ready():
    print(f"Bot connected as {client.user}")


@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.channel.id != ALLOWED_CHANNEL_ID:
        return

    if message.content == "!run":
        await message.channel.send("Crew is running... I'll notify you when done.")

        def run_in_background():
            try:
                run_crew()
                last_run["time"] = datetime.now().strftime("%Y-%m-%d %H:%M")
                last_run["status"] = "Success"
                client.loop.call_soon_threadsafe(
                    lambda: client.loop.create_task(
                        message.channel.send("Done! Check your Yahoo inbox.")
                    )
                )
            except Exception as e:
                last_run["time"] = datetime.now().strftime("%Y-%m-%d %H:%M")
                last_run["status"] = f"Failed: {str(e)[:100]}"
                client.loop.call_soon_threadsafe(
                    lambda: client.loop.create_task(
                        message.channel.send(f"Crew failed: {str(e)[:200]}")
                    )
                )

        threading.Thread(target=run_in_background).start()

    elif message.content == "!status":
        if last_run["time"]:
            await message.channel.send(
                f"Last run: {last_run['time']}\nStatus: {last_run['status']}"
            )
        else:
            await message.channel.send("No runs yet since bot started.")

    elif message.content == "!sources":
        await message.channel.send(
            "Monitoring:\n"
            "- 8 RSS feeds (TechCrunch, Verge, VentureBeat, MIT Tech Review, "
            "Ars Technica, The Decoder, ArXiv, Wired)\n"
            "- 3 scrape targets (HackerNews, ProductHunt, GitHub Trending)"
        )

    elif message.content == "!help":
        await message.channel.send(
            "**AI Content Ops Bot**\n\n"
            "`!run` -- Run crew now, sends email when done\n"
            "`!status` -- Check last run time & result\n"
            "`!sources` -- Show monitored sources\n"
            "`!help` -- This message"
        )


client.run(os.getenv("DISCORD_BOT_TOKEN"))
