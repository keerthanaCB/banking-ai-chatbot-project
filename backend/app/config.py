
import os
from dotenv import load_dotenv

load_dotenv()


class Settings:

    APP_NAME = "AI Banking Assistant"

    API_VERSION = "v1"

    DEBUG = True

    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

    DEFAULT_LANGUAGE = "en"

    DATABASE_URL = "sqlite:///./banking.db"

    SUPPORT_EMAIL = "support@aibank.com"

    MAX_TRANSACTION_LIMIT = 100000

    FRAUD_THRESHOLD = 50000


settings = Settings()
