import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = "tripgenie-secret-key"

    DATABASE_PATH = os.path.join(
        BASE_DIR,
        "database",
        "tripgenie.db"
    )