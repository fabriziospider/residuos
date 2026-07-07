# This example requires the 'members' and 'message_content' privileged intents to function.
import os

import discord
from discord.ext import commands
import random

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


@bot.command()
async def meme(ctx):
    list_images = os.listdir("Images")
    img_names = random.choice(list_images)

    with open(f"Images\\{img_names}", "rb") as file:
        picture = discord.File(file)
    await ctx.send(file=picture)


@cool.command(name='bot')
async def _bot(ctx):
    """Is the bot cool?"""
    await ctx.send('Yes, the bot is cool.')

@bot.command()
async def clasificacion_de_residuos(ctx):
    """Clasifica los residuos según su tipo."""
    await ctx.send("Clasificamos los residuos en las siguientes categorías:\n- Orgánicos,\n- Inorgánicos,\n- Reciclables,\n- Peligrosos.\nPor favor, asegúrate de separar tus residuos correctamente.")
    list_clasificacion_de_residuos = ["Orgánico", "Inorgánico", "Reciclable", "Peligroso"]
    Organico = "Residuos vegetales, estiércol, humus, microorganismos, madera, bambú, corcho, micelio, paja, cáñamo, algodón, lino, lana, seda, cuero, látex, restos de alimentos, café, té, césped, hojas secas, papel, cartón, serrín, heno, cáscaras, leña, carbón, pellets, bioetanol, biodiésel, biogás, metano, etano, propano, butano, pentano, hexano, octano, etileno, propileno, buteno, acetileno, propino, benceno, tolueno, xileno, naftaleno, antraceno, metanol, etanol, propanol, isopropanol, glicerina, mentol, fenol, timol, polifenoles, éter dietílico, tetrahidrofurano, formaldehído, acetaldehído, vainillina, acetona, progesterona, testosterona, ácido acético, ácido cítrico, ácido láctico, ácido fórmico, acetato de etilo, poliéster, triglicéridos, metilamina, adrenalina, dopamina, histamina, serotonina, urea, paracetamol, penicilina, acrilonitrilo, acetonitrilo, TNT, nitroglicerina, polietileno, polipropileno, poliestireno, PVC, PET, nailon, teflón, caucho, neopreno, poliuretano, glucosa, fructosa, sacarosa, almidón, celulosa, omega-3, colesterol, ceras, aceites, queratina, colágeno, insulina, hemoglobina, triptófano, glicina, ADN, ARN y vitaminas A, C y E."
    Inorgánico = "Residuos metálicos, vidrio, cerámica, cemento, ladrillos, piedras, arena, asfalto, plásticos, PVC, poliuretano, poliestireno, poliéster, nailon, teflón, caucho sintético, neopreno, silicona, resinas epoxi, resinas fenólicas, resinas de poliéster insaturado, resinas de poliuretano termoplástico, resinas de melamina-formaldehído y resinas de urea-formaldehído."
    Reciclable = "Residuos que pueden ser procesados y reutilizados, como papel, cartón, vidrio, metales, plásticos y textiles."
    Peligroso = "Residuos que representan un riesgo para la salud humana o el medio ambiente, como productos químicos, baterías, medicamentos, pesticidas, aceites usados y residuos electrónicos."
    await ctx.send(f"Clasificación de residuos:\n- {list_clasificacion_de_residuos[0]}: {Organico}\n- {list_clasificacion_de_residuos[1]}: {Inorgánico}\n- {list_clasificacion_de_residuos[2]}: {Reciclable}\n- {list_clasificacion_de_residuos[3]}: {Peligroso}")
