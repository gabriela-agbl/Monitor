from contextlib import closing

from src.database import conectar, ler_sql

with closing(conectar()) as conn:
    conn.executescript(ler_sql("criar_tabelas.sql"))
    conn.executescript(ler_sql("dados_ficticios.sql"))
    conn.commit()
    total = conn.execute("SELECT COUNT(*) FROM falhas_jobs").fetchone()[0]

print(f"Banco pronto: {total} falhas cadastradas")