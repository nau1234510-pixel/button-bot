import discord
from discord import app_commands
from discord.ext import commands
from typing import Optional

TOKEN = "MTU3NzMyMDQ0ODk4NTY2NTYwOA.GnNdtK.Mb-8o4QjlU2F_APWluf79ErtOl0fURvlXr4ozA"

class MyBot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix="!", intents=discord.Intents.default())

    async def setup_hook(self):
        await self.tree.sync()

bot = MyBot()

class CustomButtonView(discord.ui.View):
    def __init__(self, label: str, reply_text: Optional[str] = None, url: Optional[str] = None):
        super().__init__(timeout=None)
        
        if url:
            # Кнопка-посилання (сіра зі стрілкою, відкриває сайт без відповіді бота)
            btn = discord.ui.Button(
                label=label,
                style=discord.ButtonStyle.link,
                url=url
            )
            self.add_item(btn)
        else:
            # Звичайна синя кнопка, яка надсилає повідомлення при натисканні
            self.reply_text = reply_text
            btn = discord.ui.Button(
                label=label,
                style=discord.ButtonStyle.primary
            )
            btn.callback = self.button_callback
            self.add_item(btn)

    async def button_callback(self, interaction: discord.Interaction):
        text = self.reply_text if self.reply_text else f"{interaction.user.name} натиснув(ла) кнопку!"
        await interaction.response.send_message(text)

@bot.tree.command(name="makebutton", description="Створити кнопку з повідомленням або посиланням")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
@app_commands.describe(
    label="Текст на самій кнопці",
    reply_text="Повідомлення, яке з'явиться після натискання (якщо не вказано посилання)",
    url="Посилання, яке відкриється при натисканні (має починатися з https://)"
)
async def makebutton(
    interaction: discord.Interaction,
    label: str,
    reply_text: Optional[str] = None,
    url: Optional[str] = None
):
    if url and not url.startswith(("http://", "https://")):
        await interaction.response.send_message(
            "Посилання має починатися з `https://` або `http://`",
            ephemeral=True
        )
        return

    view = CustomButtonView(label=label, reply_text=reply_text, url=url)
    await interaction.response.send_message(view=view)

@bot.event
async def on_ready():
    print(f"Бот {bot.user} запущений і готовий до роботи!")

bot.run(TOKEN)
