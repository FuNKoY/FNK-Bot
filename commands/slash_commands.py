import discord
import aiohttp
import datetime
import random
import os
from config import ID, EMOJIS, COMMAND_IDS
from utils.version import VERSION, get_last_modified

async def setup(bot):
    МенюКнопки = await bot.loop.run_in_executor(None, lambda: __import__('views.menu').menu.setup(bot))
    АдминПанель = await bot.loop.run_in_executor(None, lambda: __import__('views.admin_panel').admin_panel.setup(bot))

    @bot.tree.command(name='меню', description='Показать панель управления')
    async def меню(interaction: discord.Interaction):
        embed = discord.Embed(
            title=f"{EMOJIS['stars']} ***Список команд FNK Бота*** {EMOJIS['stars']}",
            description=f"{interaction.user.mention}, **Выберите действие:**",
            color=discord.Color.green()
        )
        embed.add_field(name=f"{EMOJIS['info']} Информация", value="Информация о боте", inline=True)
        embed.add_field(name=f"{EMOJIS['media']} Аватар", value="Увидеть свой аватар", inline=True)
        embed.add_field(name="📶 Пинг", value="Узнать пинг бота", inline=True)
        embed.add_field(name="📌 Сервер", value="Информация о сервере", inline=True)
        embed.add_field(name=f"{EMOJIS['owner']} Владелец", value="Узнать владельца сервера", inline=True)
        embed.add_field(name=f"{EMOJIS['members']} Участники", value="Кол-во участников", inline=True)
        embed.add_field(name="🎲 Кубик", value="Бросить кубик", inline=True)
        embed.add_field(name="🪙 Монетка", value="Подбросить монетку", inline=True)
        embed.add_field(name="🔀 Число от 0-100", value="Случайное число", inline=True)
        embed.add_field(name="⏰ Время", value="Текущее время", inline=True)
        embed.add_field(name="💬 Совет", value="Полезные советы", inline=True)
        embed.add_field(name="🔁 Повтори", value="Повторить сообщение", inline=True)
        embed.add_field(name="⛅ Погода", value="Узнать погоду", inline=True)
        
        view = МенюКнопки(interaction.user.id)
        await interaction.response.send_message(embed=embed, view=view, ephemeral=True)

    @bot.tree.command(name='админ', description='Показать админ-панель')
    async def админ(interaction: discord.Interaction):
        allowed_roles = ['Администрация']
        has_role = False
        for role in interaction.user.roles:
            if role.name in allowed_roles:
                has_role = True
                break
        if not has_role:
            await interaction.response.send_message(f'{EMOJIS['warning']} У вас нет прав администратора', ephemeral=True)
            return
        embed = discord.Embed(
            title=f"{EMOJIS['moderator']} ***Список команд админ-панели*** {EMOJIS['moderator']}",
            description=f"{interaction.user.mention}, **Выберите действие:**",
            color=discord.Color.red()
        )
        embed.add_field(name="🗑️ Очистить", value="Удалить сообщения", inline=True)
        embed.add_field(name=f"{EMOJIS['minus']} Кик", value="Кикнуть участника", inline=True)
        embed.add_field(name=f"{EMOJIS['muted']} Мут", value="Замутить на время", inline=True)
        embed.add_field(name=f"{EMOJIS['unmuted']} Размут", value="Снять мут", inline=True)
        
        view = АдминПанель(interaction.user.id)
        await interaction.response.send_message(embed=embed, view=view, ephemeral=True)

    @bot.tree.command(name='погода', description='Узнать погоду в городе')
    async def погода(interaction: discord.Interaction, город: str):
        await interaction.response.defer(ephemeral=True)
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
                        await interaction.followup.send(embed=embed)
                    else:
                        await interaction.followup.send(f"{EMOJIS['warning']}  Не удалось получить данные", ephemeral=True)
                else:
                    await interaction.followup.send(f"{EMOJIS['warning']}  Город не найден", ephemeral=True)

    @bot.tree.command(name='информация', description='Узнать о боте')
    async def информация(interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        embed = discord.Embed(
            title="Немного информации о боте",
            description=f"{EMOJIS['stars']}  FNK Bot - это бот, который появился совсем недавно, но имеет не мало полезных функций как для обычного пользователя так и для администрации сервера, и в будущем будет развиваться еще больше!  {EMOJIS['stars']}",
            color=discord.Color.green()
        )
        создатель = await bot.fetch_user(ID)
        embed.add_field(name=f"{EMOJIS['developer2']}  Создатель", value=создатель.mention)
        embed.set_footer(text=f"⚙️ FNK Bot v{VERSION} | Обновлено: {get_last_modified()}")
        await interaction.followup.send(embed=embed)

    @bot.tree.command(name="аватар", description="Получить аватар")
    async def аватар(interaction: discord.Interaction, пользователь: discord.Member = None):
        if пользователь is None:
            пользователь = interaction.user
        embed = discord.Embed(
            title=f'Аватар {пользователь.name}',
            color=discord.Color.green()
        )
        embed.set_image(url=пользователь.avatar.url)
        embed.set_footer(text=f'ID: {пользователь.id}')
        await interaction.response.send_message(embed=embed, ephemeral=True)

    @bot.tree.command(name="сервер", description="Информация о сервере")
    async def сервер(interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        guild = interaction.guild
        embed = discord.Embed(
            title=guild.name,
            description=interaction.guild.description or "Описание отсутствует",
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
        await interaction.followup.send(embed=embed)
    
    @bot.tree.command(name="участники", description="Информация о участниках")
    async def участники(interaction: discord.Interaction):
        людей = sum(1 for m in interaction.guild.members if not m.bot)
        await interaction.response.send_message(f'{EMOJIS['members']} На сервере {людей} участников (всего: {interaction.guild.member_count})', ephemeral=True)
    
    @bot.tree.command(name="время", description="Узнать время")
    async def время(interaction: discord.Interaction):
        сейчас = datetime.datetime.now().strftime("%H:%M:%S")
        await interaction.response.send_message(f'⏰ Текущее время: {сейчас}', ephemeral=True)

    @bot.tree.command(name="пинг", description="Узнать пинг бота")
    async def пинг(interaction: discord.Interaction):
        задержка = round(bot.latency * 1000)
        await interaction.response.send_message(f'📶 Пинг: **{задержка}** мс', ephemeral=True)

    @bot.tree.command(name="рандом", description="Получить число От-До")
    async def рандом(interaction: discord.Interaction, от: int, до: int):
        if от > до:
            await interaction.response.send_message(f"{EMOJIS['warning']} Первое число должно быть меньше или равно второму!", ephemeral=True)
            return
        число = random.randint(от, до)
        await interaction.response.send_message(f'🎲 Случайное число от {от} до {до}: **{число}**', ephemeral=True)

    @bot.tree.command(name="бросок", description="Бросить кубик")
    async def бросок(interaction: discord.Interaction):
        результат = random.randint(1, 6)
        await interaction.response.send_message(f'🎲 Вы бросили кубик на 6 гранией, выпало: **{результат}**', ephemeral=True)

    @bot.tree.command(name="монетка", description="Бросить монетку")
    async def монетка(interaction: discord.Interaction):
        выпало = random.choice(['Орёл', 'Решка'])
        await interaction.response.send_message(f'Выпало: **{выпало}**', ephemeral=True)

    @bot.tree.command(name="сложение", description="Сложить 2 числа")
    async def сложение(interaction: discord.Interaction, a: float, b: float):
        await interaction.response.send_message(f'{a} + {b} = {a + b}', ephemeral=True)

    @bot.tree.command(name="умножение", description="Перемножить 2 числа")
    async def умножение(interaction: discord.Interaction, a: float, b: float):
        await interaction.response.send_message(f'{a} x {b} = {a * b}', ephemeral=True)
    
    @bot.tree.command(name="совет", description="Случайный совет")
    async def совет(interaction: discord.Interaction):
        советы = [
            'Пей больше воды',
            'Сделай перерыв на 5 минут',
            'Не забывай про осанку!',
            'Выключи уведомления, когда работаешь'
        ]
        await interaction.response.send_message(random.choice(советы), ephemeral=True)
    
    @bot.tree.command(name="хелп", description="Показать список команд")
    async def хелп(interaction: discord.Interaction):
        embed = discord.Embed(
            title="📖 Справка по командам FNK Bot",
            description=f"{EMOJIS['rockett']} **Нажми на команду для ее использования:**",
            color=discord.Color.green()
        )
        основные = []
        commands_info = {
            "меню": "Открыть панель управления",
            "информация": "Информация о боте",
            "сервер": "Информация о сервере",
            "аватар": "Показать аватар пользователя",
            "пинг": "Проверить задержку бота",
            "время": "Текущее время",
            "участники": "Количество участников на сервере",
        }
        for name, desc in commands_info.items():
            if name in COMMAND_IDS:
                основные.append(f"</{name}:{COMMAND_IDS[name]}> — *{desc}*")
        embed.add_field(
            name=f"{EMOJIS['point']} Основные команды",
            value=f"{EMOJIS['greenarrow']} " + f"\n{EMOJIS['greenarrow']} ".join(основные),
            inline=False
        )
        игры = []
        games_info = {
            "рандом": "Случайное число от A до B (с указанием диапазона)",
            "бросок": "Бросить кубик (1-6)",
            "монетка": "Орёл или решка",
            "совет": "Получить случайный полезный совет",
        }
        for name, desc in games_info.items():
            if name in COMMAND_IDS:
                игры.append(f"</{name}:{COMMAND_IDS[name]}> — *{desc}*")
        embed.add_field(
            name=f"{EMOJIS['gaming']} Игры и развлечения",
            value=f"{EMOJIS['greenarrow']} " + f"\n{EMOJIS['greenarrow']} ".join(игры),
            inline=False
        )
        if "админ" in COMMAND_IDS:
            embed.add_field(
                name=f"{EMOJIS['moderator']} Администрирование",
                value=f"{EMOJIS['greenarrow']}" + f"</админ:{COMMAND_IDS['админ']}> — *Панель управления сервером (только для роли **Администрация**)*",
                inline=False
            )
        полезное = []
        utility_info = {
            "погода": "Узнать погоду в городе (например: */погода Москва*)",
            "сложение": "Сложить два числа (например: */сложение 5 3*)",
            "умножение": "Умножить два числа (например: */умножение 5 3*)",
        }
        for name, desc in utility_info.items():
            if name in COMMAND_IDS:
                полезное.append(f"</{name}:{COMMAND_IDS[name]}> — *{desc}*")
        embed.add_field(
            name=f"{EMOJIS['topp']} Полезные утилиты",
            value=f"{EMOJIS['greenarrow']} " + f"\n{EMOJIS['greenarrow']} ".join(полезное),
            inline=False
        )
        embed.set_footer(text=f"⚙️ FNK Bot v{VERSION} | Обновлено: {get_last_modified()}")
        await interaction.response.send_message(embed=embed, ephemeral=True)