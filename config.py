import os
from dotenv import load_dotenv

load_dotenv()

HASHID_SALT = os.getenv("HASHID_SALT", "default_salt")
BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")
DB_PATH = os.getenv("DB_PATH", "urls.db")
