
# === Servidor Flask para mantener el bot vivo ===
from flask import Flask
from threading import Thread
import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

app = Flask(__name__)

@app.route('/')
def home():
    return "🤖 Bot de Telegram activo."

def run_flask():
    app.run(host='0.0.0.0', port=5000, debug=False)

def keep_alive():
    t = Thread(target=run_flask)
    t.daemon = True
    t.start()

# === Bot de Telegram ===
CLAVE_SECRETA = "Deamarante"
TOKEN = "8346856345:AAFPTtRZ_YJ4BFx265UgOxAldbaqLYImuR0"

esperando_clave = {}

async def iniciar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    esperando_clave[user_id] = True

    await update.message.reply_text(
        "🔐 *Bot de Consultas Tours Sagitario Servicios Vip S.a.c - Mall Plaza*\n\n"
        "Bienvenido al bot de consultas de *Tours Sagitario Servicios Vip S.a.c*.\n\n"
        "📍 Ubicados en el *Mall Plaza Trujillo*\n\n"
        "Este bot es exclusivo para personal autorizado.\n\n"
        "Por favor, introduce la contraseña de acceso para continuar.",
        parse_mode="Markdown"
    )

async def procesar_mensaje(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    texto = update.message.text.strip()

    if esperando_clave.get(user_id, False):
        if texto == CLAVE_SECRETA:
            esperando_clave[user_id] = False
            await update.message.reply_text("✅ Acceso autorizado.")
        else:
            await update.message.reply_text("❌ Clave incorrecta. Usa /start para intentarlo de nuevo.")
    else:
        await update.message.reply_text("🔒 Usa /start para iniciar nuevamente.")

def main():
    keep_alive()  # Mantiene el servidor Flask activo
    
    app_telegram = Application.builder().token(TOKEN).build()
    
    app_telegram.add_handler(CommandHandler("start", iniciar))
    app_telegram.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), procesar_mensaje))
    
    print("🤖 Bot de Telegram ejecutándose...")
    app_telegram.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()
