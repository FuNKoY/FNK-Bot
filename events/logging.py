import discord
from config import LOG_CHANNEL_ID, EMOJIS

async def log_action(bot, guild, action, moderator, target, reason=""):
    channel = bot.get_channel(LOG_CHANNEL_ID)
    if not channel:
        return
    embed = discord.Embed(
        title=f"{EMOJIS['logs']} {action}",
        color=discord.Color.green()
    )
    embed.add_field(name=f"{EMOJIS['admingreen']} Модератор", value=moderator.mention, inline=True)
    embed.add_field(name=f"{EMOJIS['staff']} Цель", value=target.mention if target else "—", inline=True)
    if reason:
        embed.add_field(name="Причина", value=reason, inline=False)
    embed.set_footer(text=f"ID модератора: {moderator.id}")
    await channel.send(embed=embed)