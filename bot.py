import logging
import random
import string
from telegram import Update, Bot
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# আপনার বট টোকেন এবং প্রাইভেট চ্যানেলের আইডি এখানে দিন
TOKEN = "8495166192:AAF4equQDsT9iCWS2IQ-x63il9IHbEi4XpY"
CHANNEL_ID = -1002323042564

# Logging সেটআপ করা হয়েছে যাতে আপনি বটের কার্যক্রম দেখতে পারেন
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

# প্রতিটি ব্যবহারকারীর অবস্থা ট্র্যাক করার জন্য একটি ডিকশনারি
user_states = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """স্টার্ট (/start) কমান্ড হ্যান্ডেল করে।"""
    user_id = update.effective_user.id
    user_states[user_id] = "waiting_for_uid"
    await update.message.reply_text(
        "আপনি যদি আমাদের একটি সম্পন্ন ফ্রিতে পেতে চান তাহলে dkwin এর আপনারই আইডি পাঠান।"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """মেসেজ হ্যান্ডেল করে।"""
    user_id = update.effective_user.id

    if user_states.get(user_id) == "waiting_for_uid":
        user_uid = update.message.text
        
        # একটি র্যান্ডম কী তৈরি করা হচ্ছে
        random_key = ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))

        # ব্যবহারকারীকে পেন্ডিং মেসেজ এবং কী পাঠানো হচ্ছে
        await update.message.reply_text(
            f"আপনার এটি পেন্ডিং আছে।\n\nএটি আপনার হ্যাকের অ্যাপ্রুভাল কি: `{random_key}`\nএটি দিয়ে আপনি হ্যাপি ব্যবহার করতে পারেন।"
        )

        # প্রাইভেট চ্যানেলে UID এবং কী পাঠানো হচ্ছে
        bot = Bot(TOKEN)
        message_to_channel = f"নতুন UID: {user_uid}\nঅ্যাপ্রুভাল কি: {random_key}"
        await bot.send_message(chat_id=CHANNEL_ID, text=message_to_channel)

        # ব্যবহারকারীর অবস্থা রিসেট করা
        del user_states[user_id]
    else:
        # যদি ব্যবহারকারী সঠিক অবস্থায় না থাকে, তাহলে /start কমান্ড ব্যবহার করতে বলা হয়
        await update.message.reply_text("দয়া করে /start কমান্ডটি ব্যবহার করুন।")

def main() -> None:
    """বট শুরু করে।"""
    application = Application.builder().token(TOKEN).build()

    # কমান্ড এবং মেসেজ হ্যান্ডলার যোগ করা হচ্ছে
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # বট পোলিং শুরু করা হচ্ছে
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()