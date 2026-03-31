import discord
import datetime
import random
import asyncio
from config import ID

async def setup(bot):
    #---------- ИНФОРМАЦИОННЫЕ КОМАНДЫ ----------
    @bot.command()
    async def информация(ctx):
        embed = discord.Embed(
            title="О боте",
            description="Это мой первый бот",
            color=discord.Color.green()
        )
        создатель = await bot.fetch_user(ID)
        embed.add_field(name="Создатель", value=создатель.mention)
        embed.set_footer(text="Впереди грядет что-то грандиозное...")
        await ctx.send(embed=embed)

    @bot.command()
    async def чат(ctx):
        await ctx.send(f'Вы сейчас в чате {ctx.channel.mention}')

    @bot.command()
    async def аватар(ctx):
        await ctx.send(ctx.author.avatar.url)

    @bot.command()
    async def сервер(ctx):
        guild = ctx.guild
        embed = discord.Embed(
            title=guild.name,
            description=guild.description or "Описание отсутствует",
            color=discord.Color.green()
        )
        if guild.icon:
            embed.set_thumbnail(url=guild.icon.url)
        embed.add_field(name="📅 Создан", value=guild.created_at.strftime("%d.%m.%Y"))
        embed.add_field(name="👥 Участников", value=guild.member_count)
        embed.add_field(name="👑 Владелец", value=guild.owner.mention)
        embed.add_field(name="💬 Каналов", value=len(guild.channels))
        embed.add_field(name="🎭 Ролей", value=len(guild.roles))
        embed.add_field(name="🌐 Регион", value=guild.preferred_locale)
        await ctx.send(embed=embed)

    @bot.command()
    async def владелец(ctx):
        await ctx.send(f'Создатель сервера: {ctx.guild.owner.mention}')

    @bot.command()
    async def участники(ctx):
        людей = sum(1 for m in ctx.guild.members if not m.bot)
        await ctx.send(f'На сервере {людей} участников (всего: {ctx.guild.member_count})')

    @bot.command()
    async def мойник(ctx):
        ник = ctx.author.nick if ctx.author.nick else ctx.author.name
        await ctx.send(f'Твой ник на этом сервере: {ник}')

    @bot.command()
    async def время(ctx):
        сейчас = datetime.datetime.now().strftime("%H:%M:%S")
        await ctx.send(f'Текущее время: {сейчас}')

    @bot.command()
    async def пинг(ctx):
        задержка = round(bot.latency * 1000)
        await ctx.send(f'Пинг: **{задержка}** мс')

    #---------- ИНТЕРАКТИВНЫЕ КОМАНДЫ ----------
    @bot.command()
    async def привет(ctx):
        await ctx.send(f'Привет, {ctx.author.name}!')

    @bot.command()
    async def рандом(ctx):
        число = random.randint(1, 100)
        await ctx.send(f'Вам выпало число: **{число}**')

    @bot.command()
    async def бросок(ctx, грани: int = 6):
        результат = random.randint(1, грани)
        await ctx.send(f'Вы бросили кубик на {грани} гранией, выпало: **{результат}**')

    @bot.command()
    async def повтори(ctx, *, текст):
        await ctx.send(текст)

    @bot.command()
    async def монетка(ctx):
        выпало = random.choice(['Орёл', 'Решка'])
        await ctx.send(f'{ctx.author.mention}, выпало: {выпало}')

    @bot.command()
    async def сложи(ctx, a: float, b: float):
        await ctx.send(f'{a} + {b} = {a + b}')

    @bot.command()
    async def умножь(ctx, a: float, b: float):
        await ctx.send(f'{a} x {b} = {a * b}')

    @bot.command()
    async def совет(ctx):
        советы = [
            'Пей больше воды',
            'Сделай перерыв на 5 минут',
            'Не забывай про осанку!',
            'Выключи уведомления, когда работаешь'
        ]
        await ctx.send(random.choice(советы))

    @bot.command()
    async def выборы(ctx, *, варианты):
        список = варианты.split()
        выбор = random.choice(список)
        await ctx.send(f'Я выбираю **{выбор}**')

    @bot.command()
    async def напомни(ctx, секунды: int, *, текст):
        await ctx.send(f'Напомню через {секунды} сек: {текст}')
        await asyncio.sleep(секунды)
        await ctx.send(f'{ctx.author.mention}, напоминание: {текст}')