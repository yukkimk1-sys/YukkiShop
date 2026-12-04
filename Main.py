import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

bot = telebot.TeleBot(os.environ["BOT_TOKEN"])

@bot.message_handler(commands=["start"])
def start(message):
    kb = InlineKeyboardMarkup()
    kb.add(InlineKeyboardButton("⭐ Telegram Stars", callback_data="stars"))
    kb.add(InlineKeyboardButton("💎 Telegram Premium", callback_data="premium"))
    kb.add(InlineKeyboardButton("📦 Мои заказы", callback_data="orders"))
    kb.add(InlineKeyboardButton("🆘 Поддержка", callback_data="support"))

    bot.send_message(
        message.chat.id,
        "🌟 YUKKISHOP 🌟\n\n💜 Добро пожаловать в наш магазин!",
        reply_markup=kb
    )

@bot.callback_query_handler(func=lambda call: True)
def buttons(call):
    messages = {
        "stars": "⭐ Каталог Telegram Stars скоро появится!",
        "premium": "💎 Каталог Telegram Premium скоро появится!",
        "orders": "📦 У вас пока нет заказов.",
        "support": "🆘 Напишите администратору."
    }
    bot.answer_callback_query(call.id)
    bot.send_message(call.message.chat.id, messages.get(call.data, "Раздел не найден."))

bot.infinity_polling()
