import csv
from datetime import datetime
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "8497645445:AAEhIL_aYxcZ3wGzL56Z3joOpScD5ZD0DOg"

# Start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to our business! 😊\n\n"
        "You can ask about:\n"
        "- price\n"
        "- location\n"
        "- contact\n"
        "Or send your message and we will respond soon!"
    )

# Help command
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Type price, location, or contact for quick info.")

# Handle messages
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text.lower()
    user_name = update.message.from_user.full_name
    time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Save to CSV
    with open("messages.csv", mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([time_now, user_name, user_message])

    # Auto replies
    if "price" in user_message:
        await update.message.reply_text("Our services start from $10.")
    elif "location" in user_message:
        await update.message.reply_text("We are located in Tashkent.")
    elif "contact" in user_message:
        await update.message.reply_text("You can contact us at +998970361699.")
    else:
        await update.message.reply_text("Thank you for your message! We will contact you soon.")

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
