INSERT OR IGNORE INTO falhas_jobs (job, etapa, mensagem, data_execucao)
VALUES
    ('carga_clientes', 'extracao', 'Timeout na origem', '2026-12-26 08:00:00'),
    ('relatorio_diario', 'exportacao', 'Arquivo em uso', '2026-12-26 09:00:00');