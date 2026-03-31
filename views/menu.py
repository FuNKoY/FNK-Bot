import discord
import random
import aiohttp
import asyncio
import datetime
import os
from config import ID, EMOJIS
from utils.version import VERSION, get_last_modified

def setup(bot):
    class МенюКнопки(discord.ui.View):
        def __init__(self, автор_id):
            super().__init__(timeout=60)
            self.автор_id = автор_id

        # ---------- СТРОКА 1: ИНФОРМАЦИЯ -----------
        @discord.ui.button(label="Информация", emoji=EMOJIS['info'], style=discord.ButtonStyle.primary, row=0)
        async def кнопка_инфо(self, interaction, button):
            if interaction.user.id != self.автор_id:
                await interaction.response.send_message(f"{EMOJIS['error']} Данное окно меню вызвали не вы", ephemeral=True)
                return
            embed = discord.Embed(
                title="Немного информации о боте",
                description=f"{EMOJIS['stars']}  FNK Bot - это бот, который появился совсем недавно, но имеет не мало полезных функций как для обычного пользователя так и для администрации сервера, и в будущем будет развиваться еще больше!  {EMOJIS['stars']}",
                color=discord.Color.green()
            )
            создатель = await bot.fetch_user(ID)
            embed.add_field(name=f"{EMOJIS['developer2']} Создатель", value=создатель.mention)
            embed.set_footer(text=f"⚙️ FNK Bot v{VERSION} | Обновлено: {get_last_modified()}")
            await interaction.response.send_message(embed=embed, ephemeral=True)
        
        @discord.ui.button(label=f"Аватар", emoji=EMOJIS['media'], style=discord.ButtonStyle.primary, row=0)
        async def кнопка_аватар(self, interaction, button):
            if interaction.user.id != self.автор_id:
                await interaction.response.send_message(f"{EMOJIS['error']} Данное окно меню вызвали не вы", ephemeral=True)
                return
            await interaction.response.send_message(interaction.user.avatar.url, ephemeral=True)

        @discord.ui.button(label="📶 Пинг", style=discord.ButtonStyle.primary, row=0)
        async def кнопка_пинг(self, interaction, button):
            if interaction.user.id != self.автор_id:
                await interaction.response.send_message(f"{EMOJIS['error']} Данное окно меню вызвали не вы", ephemeral=True)
                return
            задержка = round(bot.latency * 1000)
            await interaction.response.send_message(f'📶 Пинг: **{задержка}** мс', ephemeral=True)
        
        # ------------ СТРОКА 2: СЕРВЕР -------------
        @discord.ui.button(label="📌 Сервер", style=discord.ButtonStyle.success, row=1)
        async def кнопка_сервер(self, interaction, button):
            if interaction.user.id != self.автор_id:
                await interaction.response.send_message(f"{EMOJIS['error']} Данное окно меню вызвали не вы", ephemeral=True)
                return
            guild = interaction.guild
            embed = discord.Embed(
                title=guild.name,
                description=guild.description or "Описание отсутствует",
                color=discord.Color.green()
            )
            if guild.icon:
                embed.set_thumbnail(url=guild.icon.url)
            embed.add_field(name=f"{EMOJIS['calendarr']} Создан", value=guild.created_at.strftime("%d.%m.%Y"))
            embed.add_field(name=f"{EMOJIS['members']} Участников", value=guild.member_count)
            embed.add_field(name=f"{EMOJIS['owner']} Владелец", value=guild.owner.mention)
            embed.add_field(name="💬 Каналов", value=len(guild.channels))
            embed.add_field(name="🎭 Ролей", value=len(guild.roles))
            embed.add_field(name=f"{EMOJIS['world']} Регион", value=guild.preferred_locale)
            await interaction.response.send_message(embed=embed, ephemeral=True)

        @discord.ui.button(label=f"Владелец", emoji=EMOJIS['owner'], style=discord.ButtonStyle.success, row=1)
        async def кнопка_владелец(self, interaction, button):
            if interaction.user.id != self.автор_id:
                await interaction.response.send_message(f"{EMOJIS['error']} Данное окно меню вызвали не вы", ephemeral=True)
                return
            await interaction.response.send_message(f'{EMOJIS['owner']} Создатель сервера: {interaction.guild.owner.mention}', ephemeral=True)
        
        @discord.ui.button(label=f"Участники", emoji=EMOJIS['members'], style=discord.ButtonStyle.success, row=1)
        async def кнопка_участники(self, interaction, button):
            if interaction.user.id != self.автор_id:
                await interaction.response.send_message(f"{EMOJIS['error']} Данное окно меню вызвали не вы", ephemeral=True)
                return
            людей = sum(1 for m in interaction.guild.members if not m.bot)
            await interaction.response.send_message(f'{EMOJIS['members']} На сервере {людей} участников (всего: {interaction.guild.member_count})', ephemeral=True)
        
        # ------------- СТРОКА 3: ИГРЫ --------------
        @discord.ui.button(label="🎲 Кубик", style=discord.ButtonStyle.secondary, row=2)
        async def кнопка_кубик(self, interaction, button):
            if interaction.user.id != self.автор_id:
                await interaction.response.send_message(f"{EMOJIS['error']} Данное окно меню вызвали не вы", ephemeral=True)
                return
            результат = random.randint(1, 6)
            await interaction.response.send_message(f'🎲 Вы бросили кубик на 6 гранией, выпало: **{результат}**', ephemeral=True)

        @discord.ui.button(label="🪙 Монетка", style=discord.ButtonStyle.secondary, row=2)
        async def кнопка_монетка(self, interaction, button):
            if interaction.user.id != self.автор_id:
                await interaction.response.send_message(f"{EMOJIS['error']} Данное окно меню вызвали не вы", ephemeral=True)
                return
            выпало = random.choice(['Орёл', 'Решка'])
            await interaction.response.send_message(f'Выпало: {выпало}', ephemeral=True)

        @discord.ui.button(label="🔀 Число 0-100", style=discord.ButtonStyle.secondary, row=2)
        async def кнопка_рандом(self, interaction, button):
            if interaction.user.id != self.автор_id:
                await interaction.response.send_message(f"{EMOJIS['error']} Данное окно меню вызвали не вы", ephemeral=True)
                return
            число = random.randint(1, 100)
            await interaction.response.send_message(f'Вам выпало число {число}', ephemeral=True)

        # ----------- СТРОКА 4: ПОЛЕЗНОЕ ------------
        @discord.ui.button(label="⏰ Время", style=discord.ButtonStyle.secondary, row=3)
        async def кнопка_время(self, interaction, button):
            if interaction.user.id != self.автор_id:
                await interaction.response.send_message(f"{EMOJIS['error']} Данное окно меню вызвали не вы", ephemeral=True)
                return
            сейчас = datetime.datetime.now().strftime("%H:%M:%S")
            await interaction.response.send_message(f'⏰ Текущее время: {сейчас}', ephemeral=True)
        
        @discord.ui.button(label="💬 Cовет", style=discord.ButtonStyle.secondary, row=3)
        async def кнопка_совет(self, interaction, button):
            if interaction.user.id != self.автор_id:
                await interaction.response.send_message(f"{EMOJIS['error']} Данное окно меню вызвали не вы", ephemeral=True)
                return
            советы = [
                'Пей больше воды',
                'Сделай перерыв на 5 минут',
                'Не забывай про осанку!',
                'Выключи уведомления, когда работаешь'
            ]
            await interaction.response.send_message(random.choice(советы), ephemeral=True)

        @discord.ui.button(label="🔁 Повтори", style=discord.ButtonStyle.secondary, row=3)
        async def кнопка_повтори(self, interaction, button):
            if interaction.user.id != self.автор_id:
                await interaction.response.send_message(f"{EMOJIS['error']} Данное окно меню вызвали не вы", ephemeral=True)
                return
            await interaction.response.send_message("📝 Напиши сообщение, которое я повторю через 10 секунд:", ephemeral=True)
            def check(m):
                return m.author.id == interaction.user.id
            try:
                msg = await bot.wait_for('message', timeout=30, check=check)
                await msg.delete()
                await interaction.followup.send(f"⏰ Через 10 секунд повторю: {msg.content}", ephemeral=True)
                await asyncio.sleep(10)
                await interaction.followup.send(f"🔁 {interaction.user.mention}, вы просили повторить: {msg.content}", ephemeral=True)
            except TimeoutError:
                await interaction.followup.send("⏰ Время вышло!", ephemeral=True)

        # ----------- СТРОКА 5: ОСТАЛЬНОЕ -----------
        @discord.ui.button(label="⛅ Погода", style=discord.ButtonStyle.secondary, row=4)
        async def кнопка_погода(self, interaction, button):
            if interaction.user.id != self.автор_id:
                await interaction.response.send_message(f"{EMOJIS['error']} Данное окно меню вызвали не вы", ephemeral=True)
                return
            await interaction.response.send_message("📝 Напиши название города в чат (например, Москва)", ephemeral=True)
            def check(m):
                return m.author.id == interaction.user.id and m.channel.id == interaction.channel.id
            try:
                msg = await bot.wait_for("message", timeout=30, check=check)
                город = msg.content.strip()
                await msg.delete()
                async with aiohttp.ClientSession() as session:
                    url = f"https://wttr.in/{город}?lang=ru&format=%C|+%t|%f"
                    async with session.get(url) as response:
                        if response.status == 200:
                            данные = await response.text()
                            части = данные.split('|')
                            if len(части) >= 3:
                                состояние = части[0].strip()
                                температура = части[1].strip()
                                ощущается = части[2].strip()
                                embed = discord.Embed(
                                    title=f"⛅ Погода в {город}",
                                    color=discord.Color.green()
                                )
                                embed.add_field(name="☁️ Состояние", value=состояние, inline=False)
                                embed.add_field(name="🌡️ Температура", value=температура, inline=True)
                                embed.add_field(name="🤔 Ощущяется как", value=ощущается, inline=True)
                                await interaction.followup.send(embed=embed, ephemeral=True)
                            else:
                                await interaction.followup.send(f"{EMOJIS['error']} Не удалось получить данные", ephemeral=True)
                        else:
                            await interaction.followup.send(f"{EMOJIS['error']} Город не найден", ephemeral=True)
            except TimeoutError:
                await interaction.followup.send("⏰ Время вышло, нужно было написать город.", ephemeral=True)

    return МенюКнопки