from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import asyncio

TOKEN = "8486822186:AAGS8f9FOweriTlMxxViFCE9CafIhqSUYB4"
YOUR_USER_ID = 7949600173
TARGET_CITY = "Ville: Lens"

async def filter_messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    text = update.message.text
    if TARGET_CITY.lower() in text.lower():
        await context.bot.send_message(
            chat_id=YOUR_USER_ID,
            text=f"🏠 Nouveau logement trouvé:\n\n{text}"
        )
        print(f"✅ Sent filtered message: {text[:50]}...")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, filter_messages))

async def main():
    print("🚀 Bot is running and listening for messages...")
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await asyncio.Event().wait()

asyncio.run(main())
