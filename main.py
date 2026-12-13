
import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🇵🇹 Bem-vindo ao Betclic IA Portugal!\n\n"
        "Sou o teu assistente de análise desportiva.\n"
        "Envia /ajuda para conhecer os comandos.\n\n"
        "⚠️ Prognósticos informativos, sem garantia de ganhos."
    )

async def ajuda(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📊 COMANDOS DISPONÍVEIS\n\n"
        "/start - Iniciar o bot\n"
        "/ajuda - Ajuda\n"
        "/saldo - Ver orçamento de simulação\n"
        "/analise - Consultar análises\n\n"
        "As apostas são apenas simuladas."
    )

async def saldo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💶 Orçamento inicial de simulação: 10 €\n"
        "Nenhum dinheiro foi apostado."
    )

def main():
    if not TOKEN:
        raise RuntimeError("TELEGRAM_BOT_TOKEN não configurado")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("ajuda", ajuda))
    app.add_handler(CommandHandler("saldo", saldo))
    app.run_polling()

if __name__ == "__main__":
    main()
