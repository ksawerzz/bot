import discord
from discord.ext import commands
import random
import asyncio

intents = discord.Intents.default()
intents.message_content = True      # needed to read messages
intents.members = True              # optional but nice

bot = commands.Bot(command_prefix="!", intents=intents)

MEOW_POOL = [
    "meow", "mrrp", "miau", "mew", "mreow", "prrt", "mrow",
    "mrrrow", "mrrp?!", "meowww~", "*miau*", "mrrrrr...", "mrow!!"
]

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")
    print("Meowing ready! Invite more people to suffer :3")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    # React to mentions or randomly ~10% chance to meow unprompted
    if bot.user in message.mentions or random.random() < 0.10:
        txt = message.content.lower()

        if any(word in txt for word in ["food", "tuna", "treat", "karma", "jedzenie"]):
            await message.reply("mrrrowww!!! mrrrRRRrrr!! 🍗🍗")
        elif any(word in txt for word in ["no", "stop", "zły", "przestań"]):
            await message.reply("mrrrrr… 😾")
        else:
            intensity = random.randint(1, 6)
            meow_str = " ".join(random.choice(MEOW_POOL) for _ in range(intensity))
            await message.reply(meow_str)

    # Still process commands if you add any later
    await bot.process_commands(message)

@bot.command()
async def meow(ctx):
    """Manual meow summon"""
    intensity = random.randint(3, 8)
    await ctx.send(" ".join(random.choice(MEOW_POOL) for _ in range(intensity)))

# ────────────────────────────────────────
#  PASTE YOUR TOKEN HERE (never commit to git!)
import os
TOKEN = os.gatenv("TOKEN")

bot.run(TOKEN)