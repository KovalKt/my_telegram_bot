import logging
import os

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

from config import BOT_TOKEN
from quotes import get_random_quote

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

PORT = int(os.environ.get("PORT", "8443"))
WEBHOOK_URL = os.environ.get("WEBHOOK_URL", "https://aqueous-ridge-88309.herokuapp.com")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        f"Доброго вечора! Ми з України. {update.message.from_user.name}, надішли команду /quote "
        "щоб отримати цитату від мене "
    )


async def quote(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    logger.info("sending quote")
    await update.message.reply_text(get_random_quote())


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logger.error("Exception while handling an update:", exc_info=context.error)


def main() -> None:
    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("quote", quote))
    application.add_error_handler(error_handler)

    if os.environ.get("POLLING"):
        # Local dev mode: no public URL needed
        application.run_polling()
    else:
        application.run_webhook(
            listen="0.0.0.0",
            port=PORT,
            url_path=BOT_TOKEN,
            webhook_url=f"{WEBHOOK_URL}/{BOT_TOKEN}",
        )


if __name__ == "__main__":
    main()
