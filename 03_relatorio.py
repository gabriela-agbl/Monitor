from src.arquivos import caminho, ler_json, obter_data
from src.log import executar_etapa


def main(log):
    data = obter_data()
    resumo = ler_json(data, "resumo.json")
    linhas = [f"Falhas em {data}"]
    linhas += [f"- {job}: {total}" for job, total in resumo.items()]
    arquivo = caminho(data, "relatorio.txt")
    arquivo.write_text("\n".join(linhas), encoding="utf-8")
    log.info("Relatório gerado em %s", arquivo)

executar_etapa("relatorio", main)