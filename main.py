# These are the libraries we need to run the bot
import asyncio
import importlib.util
import os
import sys

# Discord.py is the main library for interacting with Discord
import discord
from discord.ext import commands
# This loads environment variables from a .env file
from dotenv import load_dotenv

# Load the environment variables from .env file
load_dotenv()

# Game folders contain hyphens, so they aren't importable packages. Each game has its own
# bot.py, so load them by file path under unique module names.
GAMES = {
    "netnaval_bot": os.path.join(os.path.dirname(__file__), "Games", "NetNaval-main"),
    "tictactoe_bot": os.path.join(os.path.dirname(__file__), "Games", "Tic-Tac-Toe"),
}

# This is the credits for the bot
CREDITS = {
    "creator": "EJ https://marcy-lab-community-bot.onrender.com",
}

# Add game folders to Python path so relative imports work
for folder in GAMES.values():
    sys.path.insert(0, folder)

# Load game modules dynamically since they're in subdirectories
async def load_module(bot, module_name, folder, *, package=False):
    module_path = os.path.join(folder, "bot.py")
    if package:
        spec = importlib.util.spec_from_file_location(
            module_name,
            module_path,
            submodule_search_locations=[folder],
        )
    else:
        spec = importlib.util.spec_from_file_location(module_name, module_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load bot module from {folder}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    await module.setup(bot)


# Intents tell Discord what events the bot needs to access
# message_content is needed to read what users type in commands
intents = discord.Intents.default()
intents.message_content = True
# Create the bot with multiple command prefixes (!, /, ?, .) so people can use what they prefer
bot = commands.Bot(command_prefix=("!", "/", "?", ".",), case_insensitive=True, intents=intents)


# This runs when the bot starts up and connects to Discord
@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")


# This command shows the credits and website link
@bot.command(name="credits")
async def credits(ctx):
    """Show credits for the Marcy Community Bot."""
    creator = CREDITS.get("creator", "Unknown")
    parts = creator.split(" ", 1)
    if len(parts) == 2:
        name, url = parts
        await ctx.send(f"🤖 **Marcy Community Bot**\n\nCreator: {name}\nWebsite: {url}")
    else:
        await ctx.send(f"🤖 **Marcy Community Bot**\n\nCreator: {creator}")


# This is the main function that starts everything
async def main():
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise RuntimeError("DISCORD_TOKEN is not set. Add it to a .env file or environment variable.")
    async with bot:
        # Load each game module so their commands are available
        for module_name, folder in GAMES.items():
            await load_module(bot, module_name, folder)
        # Start the bot and connect to Discord
        await bot.start(token)


# Run the main function when this file is executed directly
if __name__ == "__main__":
    asyncio.run(main())
