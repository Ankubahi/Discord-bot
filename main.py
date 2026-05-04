import discord
from discord.ext import commands
import os

TOKEN = os.getenv("MTUwMDc4NDUwOTM1NDc3NDU5OA.GQnsOE.RbUTilOpQ0dUW1WoKNQhGlFNP8mmGybHd6Kt5s")
CHANNEL_ID = 1500799905336266772  # 🔁 CHANGE THIS

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

    channel = bot.get_channel(CHANNEL_ID)

    if channel is None:
        print("❌ Channel not found")
        await bot.close()
        return

    # 🔹 FIRST EMBED
    embed1 = discord.Embed(
        title="<a:crown:1475465314098483261> Welcome to Panda Gang <a:crown:1475465314098483261>",
        description=(
            "Please review the rules below to keep this server safe and respectful.\n\n"

            "<a:Arrow2:1475464939077505116> **Respect All Members**\nNo toxicity.\n\n"
            "<a:Arrow2:1475464939077505116> **No Spam**\nAvoid flooding.\n\n"
            "<a:Arrow2:1475464939077505116> **Appropriate Content Only**\nNo NSFW.\n\n"
            "<a:Arrow2:1475464939077505116> **Follow Staff**\nRespect decisions."
        ),
        color=0x2ecc71
    )

    embed1.set_image(
        url="https://cdn.discordapp.com/attachments/1446872946302914724/1475696566948991148/standard.gif"
    )

    await channel.send(embed=embed1)

    # 🔹 SECOND EMBED
    embed2 = discord.Embed(
        title="<a:fire:1475465361976594493> Discord Terms",
        description=(
            "<a:Arrow2:1475464939077505116> Must be 13+\n\n"
            "<a:Arrow2:1475464939077505116> No illegal activity\n\n"
            "<a:Arrow2:1475464939077505116> Follow Discord rules\n\n"
            "🔗 https://discord.com/terms\n"
            "🔗 https://discord.com/guidelines"
        ),
        color=0xe74c3c
    )

    await channel.send(embed=embed2)

    print("✅ Done. Exiting...")
    await bot.close()

bot.run(TOKEN)
