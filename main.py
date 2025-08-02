
import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

CLAVE_SECRETA = "Deamarante"
TOKEN = "8346856345:AAFPTtRZ_YJ4BFx265UgOxAldbaqLYImuR0"

async def iniciar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔐 Bienvenido al bot Sagitario. Introduce la *clave de acceso* para continuar.",
        parse_mode="Markdown"
    )

async def procesar_mensaje(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = update.message.text.strip()

    if texto == CLAVE_SECRETA:
        await update.message.reply_text("✅ Acceso autorizado.")
    else:
        await update.message.reply_text("❌ Clave incorrecta. Usa /start para intentarlo de nuevo.")

def main():
    app = Application.builder().token(TOKEN).build()
    
    app.add_handler(CommandHandler("start", iniciar))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), procesar_mensaje))
    
    print("🤖 Bot en ejecución...")
    app.run_polling()

if __name__ == "__main__":
    main()
