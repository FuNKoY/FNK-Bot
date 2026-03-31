import discord
from config import MESSAGE_ID, REACTION_ROLES

async def setup_reaction_roles(bot):
    @bot.event
    async def on_raw_reaction_add(payload):
        if payload.user_id == bot.user.id:
            return
        if payload.message_id != MESSAGE_ID:
            return
        emoji = str(payload.emoji)
        if emoji not in REACTION_ROLES:
            return
        guild = bot.get_guild(payload.guild_id)
        if not guild:
            return
        role_id = REACTION_ROLES[emoji]
        role = guild.get_role(role_id)
        if not role:
            return
        member = guild.get_member(payload.user_id)
        if not member:
            return
        await member.add_roles(role)

    @bot.event
    async def on_raw_reaction_remove(payload):
        if payload.user_id == bot.user.id:
            return
        if payload.message_id != MESSAGE_ID:
            return
        emoji = str(payload.emoji)
        if emoji not in REACTION_ROLES:
            return
        guild = bot.get_guild(payload.guild_id)
        if not guild:
            return
        role_id = REACTION_ROLES[emoji]
        role = guild.get_role(role_id)
        if not role:
            return
        member = guild.get_member(payload.user_id)
        if not member:
            return
        await member.remove_roles(role)