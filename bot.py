import os
import discord
from discord.ext import commands
from gemini import gemini_search

bot = commands.Bot(intents=discord.Intents.all(), command_prefix="!")

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Bot online: {bot.user}")

@bot.tree.command()
async def gemini(interaction: discord.Interaction, query: str):
    await interaction.response.defer()
    answer = gemini_search(query)
    if answer:
        await interaction.followup.send(f"# Gemini answer to `{query}`\n{answer}")
    else:
        await interaction.followup.send("Error: Gemini couldn't process your query.")

bot.run(os.getenv("DISCORD_TOKEN"))