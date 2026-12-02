from telegram.ext import (
    Updater,
    CommandHandler,
)

from config import settings
from handlers import (
    start,
)


def main() -> None:
    updater = Updater(settings.TOKEN)
    dispatcher = updater.dispatcher

    dispatcher.add_handler(CommandHandler("start", start))

    updater.start_polling()
    updater.idle()


if __name__ == "__main__":
    main()
