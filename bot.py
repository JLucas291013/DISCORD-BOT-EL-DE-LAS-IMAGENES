import discord
from discord.ext import commands
from model import predict_image

#permisos necesarios para el bot
intents = discord.Intents.default()
intents.message_content = True

#crea una instancia del bot
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"bot conectado como {bot.user}")

@bot.command()
async def check(ctx):
    await ctx.send("Por favor, ingrese una imagen para analizar")

    def check_image(message):
        return message.author == ctx.author and message.channel == ctx.channel and len(message.attachments) > 0 
    
    try:
        message = await bot.wait_for("message", check=check_image, timeout=60.0)
        file_path = f"img/{message.attachments[0].filename}"
        await message.attachments[0].save(file_path)
        await ctx.send(predict_image(image_path = file_path, model_path = "keras_model.h5", labels_path ="labels.txt"))


    except ValueError as e:
        await ctx.send(f"no se ha recibido ninguna imagen en el tiempo limite {e}")

#el token 
bot.run('MTQxNzI4Njc4MDAzMzY5OTg2MA.G-T6VR.zOPiHTvzIeL1lg58R1IOp0G_AJ1jo2ic0Y2D-Y')
          
    