# Monitor de Jobs

Lê falhas de jobs fictícios no SQLite, consolida, gera um relatório
e envia ao Discord.

## Como rodar

1. Instale o uv e rode `uv sync`.
2. Copie `.env.example` para `.env` e preencha.
3. Rode `uv run criar_banco.py`.
4. Rode `.\executar.bat 2026-12-26`.

## Etapas

`01` extração, `02` consolidação, `03` relatório, `04` envio.
Logs em `logs/app.log`. Se o envio falhar, o relatório fica em
`outputs/<data>/pendente.txt`.

## Testes

`uv run pytest -v` e `uv run ruff check .`