# This example requires the 'members' and 'message_content' privileged intents to function.

import discord
from discord.ext import commands
import random
import os
import requests
from generador import *

description = """An example bot to showcase the discord.ext.commands extension
module.

There are a number of utility commands being showcased here."""

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='?', description=description, intents=intents)


@bot.event
async def on_ready():
    # Tell the type checker that User is filled up at this point
    assert bot.user is not None

    print(f'Logged in as {bot.user} (ID: {bot.user.id})')
    print('------')


@bot.command()
async def add(ctx, left: int, right: int):
    """Adds two numbers together."""
    await ctx.send(left + right)


@bot.command()
async def roll(ctx, dice: str):
    """Rolls a dice in NdN format."""
    try:
        rolls, limit = map(int, dice.split('d'))
    except Exception:
        await ctx.send('Format has to be in NdN!')
        return

    result = ', '.join(str(random.randint(1, limit)) for r in range(rolls))
    await ctx.send(result)


@bot.command(description='For when you wanna settle the score some other way')
async def choose(ctx, *choices: str):
    """Chooses between multiple choices."""
    await ctx.send(random.choice(choices))


@bot.command()
async def repeat(ctx, times: int, content='repeating...'):
    """Repeats a message multiple times."""
    for i in range(times):
        await ctx.send(content)


@bot.command()
async def joined(ctx, member: discord.Member):
    """Says when a member joined."""
    # Joined at can be None in very bizarre cases so just handle that as well
    if member.joined_at is None:
        await ctx.send(f'{member} has no join date.')
    else:
        await ctx.send(f'{member} joined {discord.utils.format_dt(member.joined_at)}')


@bot.group()
async def cool(ctx):
    """Says if a user is cool.

    In reality this just checks if a subcommand is being invoked.
    """
    if ctx.invoked_subcommand is None:
        await ctx.send(f'No, {ctx.subcommand_passed} is not cool')


@cool.command(name='bot')
async def _bot(ctx):
    """Is the bot cool?"""
    await ctx.send('Yes, the bot is cool.')

@bot.command()
async def password(ctx, longitud=8):
    await ctx.send(gen_pass(longitud))

@bot.command()
async def mem(ctx):
    image = random.choice(os.listdir("images"))
    with open(f'images/{image}', 'rb') as f:
        # ¡Vamos a almacenar el archivo de la biblioteca Discord convertido en esta variable!
        picture = discord.File(f)
    # A continuación, podemos enviar este archivo como parámetro.
    await ctx.send(file=picture)

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.command('duck')
async def duck(ctx):
    '''Una vez que llamamos al comando duck, 
    el programa llama a la función get_duck_image_url'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command()
async def tip(ctx):
    lista = [
        "Reduce el uso de plásticos",
        "Recicla correctamente",
        "Ahorra energía (apaga luces, usa LED) y agua",
        "No prender fuego en donde no se debe",
        "No tirar basura",
        "Separá residuos secos organicos y etc",
        "Utiliza el transporte público, bicicleta o camina para reducir emisiones de CO_2.",
        "Elige productos con menos empaques y evita la compra compulsiva de ropa",
        "Reduce el uso de aerosoles y mantén el auto en buenas condiciones, o usa el auto compartido"
        "No usar caños de escape en vehiculos",
        "Elegir, a la hora de comprar el coche, un modelo de bajo consumo energético.",
        "Llevar a revisión de manera anual el coche para comprobar que el vehículo no contamina más de lo permitido. Un coche en buen estado siempre contaminará menos.",
        "Cuidar las zonas verdes de las ciudades: muchas o pocas, funcionan como el pulmón de oxígeno de los núcleos urbanos. No generan tanto oxígeno como en el campo, pero pueden ayudar a absorber CO2.",
        "En casa, utiliza bombillas de bajo consumo: con ello lograrás tener la misma luz a través del uso de energía eficiente."
        "No derroches agua: en Fundación Aquae tenemos varios consejos al respecto que lo explican ampliamente, pero resumiendo: ducharse y no bañarse, tener un sistema de doble descarga en la cisterna del baño o cerrar los grifos cuando no estés usando el agua.",
        "Consumir productos sostenibles y reducir la carne en la dieta son dos formas de evitar la sobreproducción de alimentos y, por tanto, de reducir las emisiones.",
        "No fumar en espacios cerrados y salir a la terraza. O, si la casa lo permite, habilitar una zona para fumadores que esté aislada del resto del hogar y que pueda ventilarse con facilidad."
        "No fumar no smoke",
        "No fumar en espacios cerrados y salir a la terraza. O, si la casa lo permite, habilitar una zona para fumadores que esté aislada del resto del hogar y que pueda ventilarse con facilidad.",
        "Al cocinar, sobre todo si se fríe alimentos, ventilar bien la cocina abriendo las ventanas y usar extractores de humo, dado que la fritura produce una gran polución del aire doméstico.",
        "Usar purificadores de aire es altamente recomendable para limpiar el ambiente y que sea más saludable. Por ejemplo, ayuda a la prevención de alergias para quien no las sufre; y, para quien sí, ayuda a mitigar sus síntomas.",
        "En verano, usa de manera racional el aire acondicionado en caso de tenerlo. Encuentra la temperatura exacta para mantener la casa fresca y no abuses de su uso, dado que consume mucha energía.",
        "Tener plantas de interior de la casa ayuda a renovar el aire de forma natural y efectiva.",
    ]
    await ctx.send(random.choice(lista))

   @bot.command()
async def fundacion(ctx):
    lista = [
        "https://www.greenpeace.org/",
        "https://www.foei.org/",
        "https://www.nature.org/",
        "https://www.rainforest-alliance.org/",
    ]
    await ctx.send(random.choice(lista))

    @bot.command()
async def fundacion(ctx):
    lista = [
        "https://www.greenpeace.org/",
        "https://www.foei.org/",
        "https://www.nature.org/",
        "https://www.rainforest-alliance.org/",
    ]
    await ctx.send(random.choice(lista))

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

bot.run('ponga su token aqui')