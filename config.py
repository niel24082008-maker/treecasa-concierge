import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-insecure-key-change-me")
    DEBUG = os.environ.get("FLASK_DEBUG", "True") == "True"
    FAQ_DATA_PATH = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "data", "faq.json"
    )
    