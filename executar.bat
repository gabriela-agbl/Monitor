@echo off
cd /d "%~dp0"
uv run 01_extracao.py %1 || exit /b 1
uv run 02_consolidacao.py %1 || exit /b 1
uv run 03_analise.py %1 || exit /b 1
uv run 04_relatorio.py %1 || exit /b 1
uv run 05_envio.py %1 || exit /b 1