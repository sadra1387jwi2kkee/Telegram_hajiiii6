from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

# اطلاعات شما
TOKEN = "8183083380:AAEEkZnzl7w5LCP7v8KjJsZ3BG_0VAs3ghM"
ADMIN_ID = 5512934271

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    message = update.message.text
    username = f"@{user.username}" if user.username else "ندارد"
    
    msg = f"📩 پیام جدید:\n\n💬 {message}\n\n🆔 عددی: {user.id}\n🔗 یوزرنیم: {username}"
    
    await context.bot.send_message(chat_id=ADMIN_ID, text=msg)
    await update.message.reply_text("✅ پیامت ارسال شد.")

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("ربات فعال شد ✅")
    app.run_polling()
