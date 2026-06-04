import os
import asyncio
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
import discord
from discord.ext import commands
from gemini import gemini_search

class PingHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot online")
    def log_message(self, format, *args):
        pass

def run_server():
    server = HTTPServer(("0.0.0.0", int(os.getenv("PORT", 8080))), PingHandler)
    server.serve_forever()

threading.Thread(target=run_server, daemon=True).start()

bot = commands.Bot(intents=discord.Intents.all(), command_prefix="!")

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Bot online: {bot.user}")

@bot.tree.command()
async def gemini(interaction: discord.Interaction, query: str):
    await interaction.response.defer()
    loop = asyncio.get_event_loop()
    answer = await loop.run_in_executor(None, gemini_search, query)
    if answer:
        await interaction.followup.send(f"# Gemini answer to `{query}`\n{answer}")
    else:
        await interaction.followup.send("Error: Gemini couldn't process your query.")

bot.run(os.getenv("DISCORD_TOKEN"))