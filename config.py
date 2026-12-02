import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    TOKEN = os.getenv("TOKEN")


class RegisterStates:
    NAME, AGE, PHOTO, LOCATION, PHONE, CONFIRM = range(6)


settings = Settings()
