import discord
from discord.ext import commands
import os, random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Você logou como {bot.user}')

@bot.command()
async def meme(ctx):
    with open('images/meme1.png', 'rb') as f:
        picture = discord.File(f)
        print(os.listdir('images'))
        
    await ctx.send(file=picture)

bot.run("seu token aqui")


itens_reciclaveis = {
    "papel": [
        "jornal",
        "revista",
        "caderno",
        "caixa de papelão"
    ],
    "plastico": [
        "garrafa PET",
        "sacola plástica",
        "pote de margarina",
        "embalagem de shampoo"
    ],
    "metal": [
        "lata de refrigerante",
        "lata de conserva",
        "tampa metálica",
        "fio de cobre"
    ],
    "vidro": [
        "garrafa de vidro",
        "pote de conserva",
        "frasco de perfume",
        "copo de vidro"
    ]
}