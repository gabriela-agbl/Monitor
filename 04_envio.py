from src.arquivos import caminho, obter_data
from src.log import executar_etapa
from src.notificacao import FalhaEnvio, enviar_discord


def main(log):
    data = obter_data()
    texto = caminho(data, "relatorio.txt").read_text(encoding="utf-8")
    pendente = caminho(data, "pendente.txt")
    try:
        enviar_discord(texto)
    except FalhaEnvio:
        pendente.write_text(texto, encoding="utf-8")
        log.warning("Plano B: relatório salvo em %s", pendente)
        raise
    pendente.unlink(missing_ok=True)
    log.info("Relatório enviado")

executar_etapa("envio", main)