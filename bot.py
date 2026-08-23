import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.environ["BOT_TOKEN"]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton("🖥️ VPS", callback_data="vps"),
            InlineKeyboardButton("➕ Créer un compte", callback_data="create"),
        ],
        [
            InlineKeyboardButton("📋 Mes comptes", callback_data="accounts"),
            InlineKeyboardButton("📊 État du serveur", callback_data="status"),
        ],
        [
            InlineKeyboardButton("👤 Mon profil", callback_data="profile"),
        ],
    ]

    await update.message.reply_text(
        "🤖 Bienvenue sur KAIZEN VPS BOT !\n\n"
        "Choisis une option :",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "vps":
        text = "🖥️ VPS\n\nAucun serveur n'est encore connecté."
    elif query.data == "create":
        text = "➕ Créer un compte\n\nCette fonction sera activée lorsque ton VPS sera connecté."
    elif query.data == "accounts":
        text = "📋 Mes comptes\n\nTu n'as encore aucun compte."
    elif query.data == "status":
        text = "📊 État du serveur\n\nAucun VPS n'est actuellement connecté."
    elif query.data == "profile":
        text = f"👤 Ton identifiant Telegram : {query.from_user.id}"
    else:
        text = "Option inconnue."

    await query.edit_message_text(text)


app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))

print("🤖 KAIZEN VPS BOT démarré...")
app.run_polling()
