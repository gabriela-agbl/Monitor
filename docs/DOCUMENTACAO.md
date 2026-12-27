# Documentação: Monitor de Jobs

## Objetivo

Projeto de prática para treinar estrutura de projetos Python, preparação para
produção e uso de IA com rastreamento. Todos os dados são fictícios.

## Fluxo

```text
SQLite -> 01 extração -> 02 consolidação -> 03 análise -> 04 relatório -> 05 envio
                                               |                            |
                                        Ollama + Langfuse                Discord
```

O `executar.bat` roda as etapas em ordem e para na primeira que falhar.
As etapas trocam dados por arquivos em `outputs/<data>/`.

## Estrutura

| Caminho | Responsabilidade |
|---|---|
| `01_` a `05_*.py` | Ponto de entrada de cada etapa |
| `criar_banco.py` | Cria a tabela e insere os dados fictícios |
| `src/config.py` | Carrega o `.env` e valida `DB_PATH` |
| `src/database.py` | Conexão com o SQLite e leitura dos arquivos SQL |
| `src/arquivos.py` | Data de execução e leitura e escrita de arquivos |
| `src/extracao.py` | Consulta as falhas |
| `src/consolidacao.py` | Conta falhas por job |
| `src/agente.py` | Chamada ao modelo e regras de reserva |
| `src/notificacao.py` | Envio ao Discord com novas tentativas |
| `src/log.py` | Logs, duração e código de saída |
| `sql/` | Consultas separadas do código |
| `tests/` | Testes sem banco, modelo ou Discord reais |

## Configuração (`.env`)

| Variável | Uso |
|---|---|
| `DB_PATH` | Caminho do banco, ex.: `data/monitor.db` |
| `DISCORD_WEBHOOK_URL` | Webhook do canal |
| `LANGFUSE_PUBLIC_KEY` | Chave pública do projeto |
| `LANGFUSE_SECRET_KEY` | Chave secreta do projeto |
| `LANGFUSE_BASE_URL` | Endereço do Langfuse |

O `.env` nunca vai para o Git.

## Falhas e fallbacks

| Situação | Comportamento |
|---|---|
| Modelo indisponível ou resposta vazia | Usa regras simples e marca `[regra]` |
| Discord com timeout, erro de conexão, 429 ou 5xx | Até 3 tentativas |
| Outro erro HTTP | Não repete |
| Envio sem sucesso | Salva `pendente.txt` e termina com código 1 |
| Erro em qualquer etapa | Registra em `logs/app.log` e termina com código 1 |

Erros de configuração que ocorrem ao importar os módulos aparecem só no
terminal.

Para reenviar um pendente: `uv run 05_envio.py <data>`.

## Qualidade

O GitHub Actions roda `uv sync --locked`, `ruff` e `pytest` a cada push e pull
request.

## Limitações

- A análise é uma chamada ao modelo, não um agente que escolhe ações.
- As sugestões do modelo podem estar erradas e precisam de conferência.
- Mensagens acima de 2000 caracteres são cortadas.
- Após um timeout, o Discord pode receber a mensagem duplicada.
- Prompts e respostas vão para o Langfuse: não use dados reais sem autorização.
