from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import random
import asyncio
import time

TOKEN = "8794000180:AAERvqD-FI8VNhGJ7U_VsY9VS3F0uG2QHs8"

# Anti-spam cooldown (seconds)
user_last_message = {}

COOLDOWN = 3

# Auto reply messages (God-tier style 😎)
REPLIES = [
    "⚠️ Hey {name}! I'm currently offline right now.\n⏳ I'll get back to you as soon as I can. Thanks for your patience! 🙏",
    "👋 Hello {name}!\nI'm not available at the moment 😴\nBut don't worry, I'll reply soon! 💬✨",
    "🚫 Sorry {name}, I'm offline right now.\n📩 Your message is important — I'll respond ASAP! 💯",
    "🕒 Hey {name}!\nI'm currently away...\n💡 I'll reply once I'm back online. Stay awesome 😎🔥",
    "📴 Hi {name}!\nI'm offline right now.\n🚀 Expect a reply soon — thanks for messaging! 🙌"
]

async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_id = user.id
    name = user.first_name if user.first_name else "there"

    current_time = time.time()

    # Anti-spam check
    if user_id in user_last_message:
        if current_time - user_last_message[user_id] < COOLDOWN:
            return

    user_last_message[user_id] = current_time

    # Typing effect
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")
    await asyncio.sleep(1.5)

    # Random reply
    reply = random.choice(REPLIES).format(name=name)

    await update.message.reply_text(reply)

# Start bot
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), auto_reply))

print("🤖 Bot is running...")

app.run_polling()