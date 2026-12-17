import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / ".env")


class ConfigReader:

    @staticmethod
    def get_url():
        return os.getenv("URL")

    @staticmethod
    def get_browser():
        return os.getenv("BROWSER")

    @staticmethod
    def get_login_title():
        return os.getenv("LOGIN_TITLE")

    @staticmethod
    def get_home_title():
        return os.getenv("HOME_TITLE")

    @staticmethod
    def get_timeout():
        return int(os.getenv("TIMEOUT"))