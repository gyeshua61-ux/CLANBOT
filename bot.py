import discord
from discord.ext import commands, tasks
from discord import app_commands
import os
import datetime
import pytz

zona_horaria = pytz.timezone('America/Caracas')

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"✅ Bot conectado como {bot.user}")
    aviso_guerra.start()
    aviso_exp.start()

# BIENVENIDA A NUEVOS
@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.text_channels, name="general")
    if channel:
        await channel.send(f"👋 ¡Bienvenido al clan, {member.mention}! 🎉\nEscribe `/reglas` para ver las normas.")

# RECEPCIONISTA VIRTUAL Y AUTO-MOD
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    
    # Auto-Mod: Filtrar malas palabras
    malas_palabras = ["puta", "mierda", "pendejo", "cabron"]
    if any(palabra in message.content.lower() for palabra in malas_palabras):
        await message.delete()
        await message.channel.send(f"⚠️ {message.author.mention}, ese lenguaje no está permitido.", delete_after=5)
        return

    # Recepcionista (solo si no es un comando con /)
    msg = message.content.lower()
    if not msg.startswith('/'):
        if any(palabra in msg for palabra in ["hola", "buenas", "saludos", "que tal"]):
            await message.reply(f"¡Hola {message.author.mention}! 👋 Bienvenido al chat del clan. Si necesitas ayuda, pregunta por la guerra o escribe `/reglas`.")
        
        elif any(palabra in msg for palabra in ["guerra", "jueves", "sabado", "sábado"]):
            await message.reply("⚔️ ¡Las guerras de clan son los **Jueves y Sábados**! Prepárate y conecta a Free Fire. 🔥")
        
        elif any(palabra in msg for palabra in ["experiencia", "lunes", "exp", "1000"]):
            await message.reply("📈 ¡Los **Lunes** toca hacer **1000 de Experiencia** en el clan! ¡A darle con todo! 💪")
        
        elif any(palabra in msg for palabra in ["admin", "dueño", "yeshua"]):
            await message.reply("👑 El administrador del clan está notificado. Si no responde rápido, es porque está jugando o ocupado. ¡Espera un momento!")

    await bot.process_commands(message)

# AVISOS AUTOMÁTICOS
@tasks.loop(minutes=1)
async def aviso_guerra():
    ahora = datetime.datetime.now(zona_horaria)
    if ahora.weekday() in [3, 5] and ahora.hour == 20 and ahora.minute == 0:
        canal = discord.utils.get(bot.get_all_channels(), name="general")
        if canal:
            await canal.send("🚨 **¡ATENCIÓN CLAN!** 🚨\n⚔️ Es día de **GUERRA DE CLANES**. ¡Todos a conectar a Free Fire ya! @everyone")

@tasks.loop(minutes=1)
async def aviso_exp():
    ahora = datetime.datetime.now(zona_horaria)
    if ahora.weekday() == 0 and ahora.hour == 9 and ahora.minute == 0:
        canal = discord.utils.get(bot.get_all_channels(), name="general")
        if canal:
            await canal.send("📈 **¡NUEVA SEMANA!** 📈\nEs lunes, recuerden que la meta es hacer **1000 de Experiencia**. ¡A darle! 💪 @everyone")

# COMANDOS
@bot.tree.command(name="honor", description="Muestra el honor del clan")
async def honor(interaction: discord.Interaction):
    await interaction.response.send_message("🏆 **Honor del clan:** 12,500 pts\n📊 Meta semanal: 15,000 pts")

@bot.tree.command(name="donar", description="Registra una donación")
@app_commands.describe(cantidad="Cantidad donada")
async def donar(interaction: discord.Interaction, cantidad: int):
    await interaction.response.send_message(f"✅ {interaction.user.mention} donó **{cantidad}** pts al clan.")

@bot.tree.command(name="ranking", description="Top donadores")
async def ranking(interaction: discord.Interaction):
    await interaction.response.send_message("🥇 Jugador1 — 3,200 pts\n🥈 Jugador2 — 2,800 pts\n🥉 Jugador3 — 2,100 pts")

@bot.tree.command(name="reglas", description="Muestra las reglas del clan")
async def reglas(interaction: discord.Interaction):
    await interaction.response.send_message("📜 **REGLAS:**\n1. Respeto.\n2. Participar en guerras.\n3. Lenguaje adecuado.\n4. ¡Subir el honor!")

@bot.tree.command(name="guerra", description="Avisa a todos que es hora de la guerra")
@app_commands.default_permissions(administrator=True)
async def guerra(interaction: discord.Interaction):
    await interaction.response.send_message(f"🚨 ¡ATENCIÓN CLAN! {interaction.user.mention} ha llamado a la guerra.\n⚔️ ¡Todos a Free Fire ya! @everyone")

bot.run(os.getenv("TOKEN"))
