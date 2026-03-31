import discord
import asyncio
from events.logging import log_action
from config import EMOJIS

def setup(bot):
    class АдминПанель(discord.ui.View):
        def __init__(self, автор_id):
            super().__init__(timeout=60)
            self.автор_id = автор_id

        @discord.ui.button(label='🗑️ Очистить', style=discord.ButtonStyle.danger, row=0)
        async def кнопка_очистить(self, interaction, button):
            if interaction.user.id != self.автор_id:
                await interaction.response.send_message(f"{EMOJIS['warning']} У вас нет прав администратора", ephemeral=True)
                return
            await interaction.response.send_message('📝 Напишите в чат кол-во сообщений для удаления (1-100):', ephemeral=True)
            def check(m):
                return m.author.id == interaction.user.id and m.channel.id == interaction.channel.id
            try:
                msg = await bot.wait_for('message', timeout=30, check=check)
                количество = int(msg.content)
                if количество < 1 or количество > 100:
                    await interaction.followup.send(f'{EMOJIS['info']} Укажите число от 1 до 100', ephemeral=True)
                    return
                await msg.delete()
                удалено = await interaction.channel.purge(limit=количество)
                await log_action(bot, interaction.guild, "Очистка чата", interaction.user, None, f"{количество} сообщений")
                await interaction.followup.send(f'{EMOJIS['okk']} Удалено {количество} сообщений', ephemeral=True)
            except ValueError:
                await interaction.followup.send(f'{EMOJIS['error']} Это не число', ephemeral=True)
            except TimeoutError:
                await interaction.followup.send('⏰ Время вышло', ephemeral=True)
        
        @discord.ui.button(label='Кикнуть', emoji=EMOJIS['minus'], style=discord.ButtonStyle.danger, row=0)
        async def кнопка_кик(self, interaction, button):
            if interaction.user.id != self.автор_id:
                await interaction.response.send_message(f"{EMOJIS['warning']} У вас нет прав администратора", ephemeral=True)
                return
            await interaction.response.send_message('📝 Напишите через "@" участника которого кикнуть:', ephemeral=True)
            def check(m):
                return m.author.id == interaction.user.id and m.channel.id == interaction.channel.id
            try:
                msg = await bot.wait_for('message', timeout=30, check=check)
                if not msg.mentions:
                    await interaction.followup.send(f'{EMOJIS['error']} Нужно упомянуть пользователя', ephemeral=True)
                    return
                участник = msg.mentions[0]
                await msg.delete()
                if участник == interaction.user:
                    await interaction.followup.send(f'{EMOJIS['error']} Нельзя кикнуть себя', ephemeral=True)
                    return
                await участник.kick(reason=f'Кикнут {interaction.user.name}')
                await log_action(bot, interaction.guild, "Кик", interaction.user, участник)
                await interaction.followup.send(f'{EMOJIS['okk']} {участник.name} был кикнут', ephemeral=True)
            except TimeoutError:
                await interaction.followup.send('⏰ Время вышло', ephemeral=True)
            except discord.Forbidden:
                await interaction.followup.send(f'{EMOJIS['error']} У бота нет прав кикать', ephemeral=True)
        
        @discord.ui.button(label=f'Мут', emoji=EMOJIS['muted'], style=discord.ButtonStyle.danger, row=0)
        async def кнопка_мут(self, interaction, button):
            if interaction.user.id != self.автор_id:
                await interaction.response.send_message(f"{EMOJIS['warning']} У вас нет прав администратора", ephemeral=True)
                return
            await interaction.response.send_message('📝 Напишите: @пользователь время (в минутах)\nПример: "@User 5"', ephemeral=True)
            def check(m):
                return m.author.id == interaction.user.id and m.channel.id == interaction.channel.id
            try:
                msg = await bot.wait_for('message', timeout=30, check=check)
                if not msg.mentions:
                    await interaction.followup.send(f'{EMOJIS['error']} Нужно упомянуть пользователя', ephemeral=True)
                    return
                части = msg.content.split()
                if len(части) < 2:
                    await interaction.followup.send(f'{EMOJIS['error']} Недостаточно данных', ephemeral=True)
                    return
                try:
                    минуты = int(части[-1])
                except:
                    await interaction.followup.send(f'{EMOJIS['error']} Время должно быть числом', ephemeral=True)
                    return
                участник = msg.mentions[0]
                await msg.delete()
                muted_role = discord.utils.get(interaction.guild.roles, name="В муте")
                if not muted_role:
                    muted_role = await interaction.guild.create_role(name="В муте")
                    for channel in interaction.guild.channels:
                        await channel.set_permissions(muted_role, send_messages=False)
                await участник.add_roles(muted_role)
                await log_action(bot, interaction.guild, "Мут", interaction.user, участник, f"{минуты} мин")
                await interaction.followup.send(f"{EMOJIS['okk']} {участник.name} замучен на {минуты} мин", ephemeral=True)
                asyncio.create_task(self.auto_unmute(участник, muted_role, минуты, interaction))
            except TimeoutError:
                await interaction.followup.send("⏰ Время вышло!", ephemeral=True)
        
        async def auto_unmute(self, участник, muted_role, минуты, interaction):
            await asyncio.sleep(минуты * 60)
            await участник.remove_roles(muted_role)
            try:
                await interaction.channel.send(f"{EMOJIS['unmuted']} {участник.mention} размучен (автоматически)")
            except:
                pass
            
        @discord.ui.button(label=f"Размут", emoji=EMOJIS['unmuted'], style=discord.ButtonStyle.secondary, row=1)
        async def кнопка_размут(self, interaction, button):
            if not interaction.user.guild_permissions.administrator:
                await interaction.response.send_message(f"{EMOJIS['warning']} У вас нет прав администратора", ephemeral=True)
                return
            await interaction.response.send_message("📝 Напишите @упоминание пользователя для размута:", ephemeral=True)
            def check(m):
                return m.author.id == interaction.user.id and m.channel.id == interaction.channel.id
            try:
                msg = await bot.wait_for('message', timeout=30, check=check)
                if not msg.mentions:
                    await interaction.followup.send(f"{EMOJIS['error']} Нужно упомянуть пользователя", ephemeral=True)
                    return
                участник = msg.mentions[0]
                await msg.delete()
                muted_role = discord.utils.get(interaction.guild.roles, name="В муте")
                if muted_role in участник.roles:
                    await участник.remove_roles(muted_role)
                    await log_action(bot, interaction.guild, "Размут", interaction.user, участник)
                    await interaction.followup.send(f"{EMOJIS['okk']} {участник.name} размучен", ephemeral=True)
                else:
                    await interaction.followup.send(f"{EMOJIS['error']} {участник.name} не в муте", ephemeral=True)
            except TimeoutError:
                await interaction.followup.send("⏰ Время вышло!", ephemeral=True)

    return АдминПанель