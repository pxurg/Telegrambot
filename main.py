import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# Loggingni sozlash
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Kengaytirilgan ma'lumotlar bazasi
GRAMMAR_TOPICS = {
    "present simple": (
        "📚 <b>PRESENT SIMPLE — Hozirgi Oddiy Zamon</b>\n\n"
        "📌 <b>Ishlatilishi:</b>\n"
        "1. Doimiy takrorlanuvchi harakatlar (I go to school every day).\n"
        "2. Umumiy faktlar (The sun rises in the east).\n"
        "3. Doimiy holatlar (I live in Tashkent).\n\n"
        "✅ <b>Formula (Positive):</b>\n"
        "• I/You/We/They + V1 (I play football)\n"
        "• He/She/It + V1 + <b>s/es</b> (He play<b>s</b> football)\n\n"
        "❌ <b>Inkor (Negative):</b>\n"
        "• I/You/We/They + <b>don't</b> + V1\n"
        "• He/She/It + <b>doesn't</b> + V1 (S qo'shimchasi tushib qoladi)\n\n"
        "❓ <b>So'roq (Question):</b>\n"
        "• <b>Do</b> I/you/we/they + V1?\n"
        "• <b>Does</b> he/she/it + V1?"
    ),
    "comparatives and superlatives": (
        "⚖️ <b>Sifat Darajalari (Comparatives & Superlatives)</b>\n\n"
        "1️⃣ <b>Comparative (Qiyosiy daraja):</b>\n"
        "Ikki narsa yoki shaxsni o'zaro solishtirish uchun.\n"
        "• Bir bo'g'inli: <b>-er + than</b> (Small -> Smaller than)\n"
        "• Ko'p bo'g'inli: <b>more + sifat + than</b> (More beautiful than)\n\n"
        "2️⃣ <b>Superlative (Orttirma daraja):</b>\n"
        "Bir narsani guruhdagi barchasidan ustun qo'yish uchun.\n"
        "• Bir bo'g'inli: <b>the + -est</b> (The smallest)\n"
        "• Ko'p bo'g'inli: <b>the most + sifat</b> (The most beautiful)\n\n"
        "⚠️ <b>Irregular (Noto'g'ri):</b>\n"
        "Good - Better - The best\n"
        "Bad - Worse - The worst\n"
        "Far - Further - The furthest"
    ),
    "wh questions": (
        "❓ <b>WH-Questions (Maxsus savollar)</b>\n\n"
        "Bu savollar aniq ma'lumot olish uchun beriladi:\n\n"
        "• <b>Who</b> (Kim) — Odamlarni so'rash uchun. <i>(Who is your teacher?)</i>\n"
        "• <b>What</b> (Nima/Qanday) — Narsalar yoki kasblarni so'rash uchun. <i>(What is your name?)</i>\n"
        "• <b>Where</b> (Qayerda) — Joylarni so'rash uchun. <i>(Where is my phone?)</i>\n"
        "• <b>When</b> (Qachon) — Vaqtni so'rash uchun. <i>(When is the party?)</i>\n"
        "• <b>Why</b> (Nega) — Sababini so'rash uchun. <i>(Why are you late?)</i>\n"
        "• <b>How</b> (Qanday) — Holat yoki usulni so'rash uchun. <i>(How are you?)</i>"
    ),
    "asking people to do things": (
        "🙏 <b>Asking people to do things (Iltimos qilish)</b>\n\n"
        "Ingliz tilida biror narsani xushmuomalalik bilan so'rash usullari:\n\n"
        "1️⃣ <b>Can you...?</b> (Do'stona/Oddiy)\n"
        "<i>Can you pass the salt, please?</i>\n\n"
        "2️⃣ <b>Could you...?</b> (Xushmuomala/Rasmiy)\n"
        "<i>Could you explain this again?</i>\n\n"
        "3️⃣ <b>Would you mind + V-ing...?</b> (Juda xushmuomala)\n"
        "<i>Would you mind closing the door?</i>\n\n"
        "💡 <b>Javob berish:</b>\n"
        "Sure! / No problem / I'm sorry, I can't right now."
    )
}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🇬🇧 <b>English Grammar Bot'ga xush kelibsiz!</b>\n\n"
        "Batafsil ma'lumot olish uchun mavzu nomini yozing:\n\n"
        "• <b>Present Simple</b>\n"
        "• <b>Comparatives and Superlatives</b>\n"
        "• <b>Wh Questions</b>\n"
        "• <b>Asking people to do things</b>",
        parse_mode="HTML"
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text.lower().strip()

    if user_text in GRAMMAR_TOPICS:
        await update.message.reply_text(GRAMMAR_TOPICS[user_text], parse_mode="HTML")
    else:
        # Qidiruvni biroz osonlashtirish (masalan, "wh" deb yozsa ham topsin)
        found = False
        for topic in GRAMMAR_TOPICS:
            if user_text in topic and len(user_text) > 2:
                await update.message.reply_text(GRAMMAR_TOPICS[topic], parse_mode="HTML")
                found = True
                break

        if not found:
            await update.message.reply_text(
                "😔 Kechirasiz, bu mavzu bo'yicha ma'lumot topilmadi.\n"
                "Iltimos, mavzu nomini to'g'ri yozganingizni tekshiring.",
                parse_mode="HTML"
            )


def main():
    TOKEN = "8754758143:AAFe1NcQc9P-SRiPNmPxdfERz1pB7IhKOMI"
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))

    print("Bot kengaytirilgan rejimda ishlamoqda! ✅")
    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()