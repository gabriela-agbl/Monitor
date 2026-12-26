CREATE TABLE IF NOT EXISTS falhas_jobs (
    id INTEGER PRIMARY KEY,
    job TEXT NOT NULL,
    etapa TEXT NOT NULL,
    mensagem TEXT NOT NULL,
    data_execucao TEXT NOT NULL,
    UNIQUE (job, etapa, data_execucao)
);