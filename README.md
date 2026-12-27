# Monitor de Jobs
Lê falhas de jobs fictícios no SQLite, consolida, analisa cada falha com um
modelo local (Ollama) e envia o relatório ao Discord. O rastreamento das
chamadas ao modelo fica no Langfuse.

## Requisitos

- Windows e [uv](https://docs.astral.sh/uv/)
- [Ollama](https://ollama.com/download) com o modelo `llama3.2:3b`
- Um webhook do Discord e um projeto no Langfuse

## Como rodar

```powershell
uv sync
Copy-Item .env.example .env   # preencha os valores
ollama pull llama3.2:3b
uv run criar_banco.py
.\executar.bat 2026-12-26
```

Sem informar a data, o projeto usa a data de hoje.

## Etapas

| Script | O que faz | Gera em `outputs/<data>/` |
|---|---|---|
| `01_extracao.py` | Busca as falhas da data | `falhas.json` |
| `02_consolidacao.py` | Conta falhas por job | `resumo.json` |
| `03_analise.py` | Sugere o que verificar | `analise.txt` |
| `04_relatorio.py` | Monta o relatório | `relatorio.txt` |
| `05_envio.py` | Envia ao Discord | `pendente.txt`, se falhar |

## Testes

```powershell
uv run pytest -v
uv run ruff check .
```

Mais detalhes em [docs/DOCUMENTACAO.md](docs/DOCUMENTACAO.md).
