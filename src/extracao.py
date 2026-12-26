import sqlite3
from contextlib import closing

from src.database import conectar, ler_sql


def extrair(data: str) -> list[dict]:
    with closing(conectar()) as conn:
        conn.row_factory = sqlite3.Row
        linhas = conn.execute(ler_sql("buscar_falhas.sql"), (data,))
        return [dict(linha) for linha in linhas]