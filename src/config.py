import os
from pathlib import Path

from dotenv import load_dotenv

RAIZ = Path(__file__).resolve().parent.parent
load_dotenv(RAIZ / ".env")

caminho = os.getenv("DB_PATH")
if not caminho:
    raise RuntimeError(f"DB_PATH não definido. Confira {RAIZ / '.env'}.")

DB_PATH = RAIZ / caminho