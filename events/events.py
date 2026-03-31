import discord
import random
from events.reaction_roles import setup_reaction_roles
from config import EMOJIS

def setup(bot):
    @bot.event
    async def on_ready():
        print(f'Бот {bot.user} запущен!')
        await bot.change_presence(
            status=discord.Status.online,
            activity=discord.Activity(
                type=discord.ActivityType.watching,
                name="используй /хелп чтобы начать"
            )
        )
        try:
            synced = await bot.tree.sync()
            print(f'✅ Синхронизировано {len(synced)} слэш-команд')
            await setup_reaction_roles(bot)
        except Exception as e:
            print(f'❌ Ошибка синхронизации: {e}')

    @bot.event
    async def on_member_join(member):
        channel = discord.utils.get(member.guild.text_channels, name="основной")
        if channel:
            await channel.send(f"{EMOJIS['newmember']}  Добро пожаловать на сервер, {member.mention}!")

    @bot.event
    async def on_message(message):
        if message.author == bot.user:
            return
        if message.content.startswith('!') or message.content.startswith('/'):
            await bot.process_commands(message)
            return
        текст = message.content.lower()
        ответы = {
            "сима": ["Сима больше не жива", "Сима завтра умрет", "Сима на небесах"],
            "миша": ["Миша и Вадим совокупляются", "Миша волосатое чмо"]
        }
        for слово, варианты in ответы.items():
            if слово in текст:
                await message.channel.send(random.choice(варианты))
                break
        
        рандомные_ответы = [
            {'слово': 'мурад', 'ответы': ['💥 взорвал шарагу', '🤫 запер детей в подвале'], 'шанс': 10}
            ]
        for item in рандомные_ответы:
            if item['слово'] in текст:
                if random.randint(1, 100) <= item['шанс']:
                    await message.channel.send(random.choice(item['ответы']))
                break
    
    @bot.tree.error
    async def on_error(interaction: discord.Interaction, error: Exception):
        print(f"Ошибка в команде {interaction.command.name if interaction.command else 'unknown'}: {error}")
        if isinstance(error, discord.errors.NotFound):
            print("→ Взаимодействие уже завершено, уведомление не требуется")
            return
        if isinstance(error, discord.app_commands.errors.CommandInvokeError):
            original = error.original
            if isinstance(original, discord.errors.NotFound):
                print("→ Команда не найдена или взаимодействие устарело")
                return
        try:
            if not interaction.response.is_done():
                await interaction.response.send_message(
                    f"{EMOJIS['error']} Что-то пошло не так... Попробуй позже!",
                    ephemeral=True
                )
            else:
                try:
                    await interaction.followup.send(
                        f"{EMOJIS['error']} Что-то пошло не так... Попробуй позже!",
                        ephemeral=True
                    )
                except:
                    pass
        except Exception as e:
            print(f"Не удалось отправить сообщение об ошибке: {e}")