@bot.command()
async def ecohelp(ctx):
    embed = discord.Embed(
        title="🌍 Ayudá al planeta",
        description="Estas fundaciones trabajan para cuidar el medio ambiente:",
        color=0x2ecc71
    )

    embed.add_field(name="🌱 Greenpeace", value="https://www.greenpeace.org/", inline=False)
    embed.add_field(name="🐼 WWF", value="https://www.worldwildlife.org/", inline=False)
    embed.add_field(name="🌎 Amigos de la Tierra", value="https://www.foei.org/", inline=False)
    embed.add_field(name="🌿 The Nature Conservancy", value="https://www.nature.org/", inline=False)
    embed.add_field(name="🌳 Rainforest Alliance", value="https://www.rainforest-alliance.org/", inline=False)

    embed.set_footer(text="Cada acción cuenta 💚")

    await ctx.send(embed=embed)
