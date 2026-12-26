import sqlite3

from src.config import DB_PATH, RAIZ


def conectar():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)

def ler_sql(nome: str) -> str:
    return (RAIZ / "sql" / nome).read_text(encoding="utf-8")