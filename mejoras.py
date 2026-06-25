import discord
from discord.ext import commands
import json
import random

bot = commands.Bot(command_prefix="!")

# Diccionario para guardar los gustos de los usuarios
usuarios = {}

# Leer gustos guardados al iniciar el bot
try:
    with open("usuarios.json", "r") as f:
        usuarios = json.load(f)
except FileNotFoundError:
    usuarios = {}

# Comando para que el usuario diga su gusto
@bot.command()                      
async def gusto(ctx, argumento):
    usuarios[str(ctx.author.id)] = argumento
    with open("usuarios.json", "w") as f:
        json.dump(usuarios, f)
    await ctx.send(f"¡Listo! Guardé tu gusto: {argumento} 🎉")

# Comando para recomendar algo según el gusto del usuario
@bot.command()
async def recomendar(ctx):
    user_id = str(ctx.author.id)
    gusto = usuarios.get(user_id, None)

    if gusto is None:
        await ctx.send("Primero usa `!gusto` para decirme cuál es tu preferencia 😉")
        return

    # Paso 6: recomendaciones más inteligentes con emojis
    recomendaciones = {
        "videojuegos": ["Minecraft 🎮", "Fortnite 🔫", "Among Us 👽"],
        "música": ["Rock 🤘", "Pop 🎤", "Jazz 🎷"],
        "comida": ["Pizza 🍕", "Sushi 🍣", "Helado 🍨"]
    }

    # Si hay recomendaciones para ese gusto, elegimos una al azar
    opciones = recomendaciones.get(gusto.lower(), [f"{gusto} 😄"])
    recomendacion = random.choice(opciones)

    await ctx.send(f"Como te gustan {gusto}, te recomiendo: {recomendacion}")

# Arranca el bot (pon tu token real aquí)
bot.run("ponga su token aqui")