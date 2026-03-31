import os
import asyncio
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.all()
bot = commands.Bot(command_prefix='!!!', intents=intents)

async def load_extensions():
    await bot.load_extension('commands.slash_commands')
    await bot.load_extension('commands.prefix_commands')
    from events.events import setup as setup_events
    setup_events(bot)

async def main():
    async with bot:
        await load_extensions()
        await bot.start(TOKEN)

from flask import Flask
import threading

flask_app = Flask('')

@flask_app.route('/')
def home():
    return "Бот FNK Bot работает!"

def run_flask():
    flask_app.run(host='0.0.0.0', port=8080)

threading.Thread(target=run_flask).start()

asyncio.run(main())