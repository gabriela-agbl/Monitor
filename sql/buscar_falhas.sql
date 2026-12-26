SELECT job, etapa, mensagem, data_execucao
FROM falhas_jobs
WHERE date(data_execucao) = ?
ORDER BY data_execucao;