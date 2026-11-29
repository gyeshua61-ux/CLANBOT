import discord
from discord.ext import commands
from discord import app_commands
import os

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"✅ Bot conectado como {bot.user}")

@bot.tree.command(name="honor", description="Muestra el honor del clan")
async def honor(interaction: discord.Interaction):
    await interaction.response.send_message(
        "🏆 **Honor del clan:** 12,500 pts\n"
        "📊 Meta semanal: 15,000 pts\n"
        "🔥 ¡Faltan 2,500 pts!"
    )

@bot.tree.command(name="donar", description="Registra una donación")
@app_commands.describe(cantidad="Cantidad donada")
async def donar(interaction: discord.Interaction, cantidad: int):
    await interaction.response.send_message(
        f"✅ {interaction.user.mention} donó **{cantidad}** pts al clan. ¡Gracias!"
    )

@bot.tree.command(name="ranking", description="Top donadores")
async def ranking(interaction: discord.Interaction):
    await interaction.response.send_message(
        "🥇 Jugador1 — 3,200 pts\n"
        "🥈 Jugador2 — 2,800 pts\n"
        "🥉 Jugador3 — 2,100 pts"
    )

bot.run(os.getenv("TOKEN"))
