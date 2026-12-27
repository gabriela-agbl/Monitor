from src.arquivos import caminho, ler_json, obter_data
from src.log import executar_etapa


def main(log):
    data = obter_data()
    resumo = ler_json(data, "resumo.json")
    analise = caminho(data, "analise.txt").read_text(encoding="utf-8")

    linhas = [f"Falhas em {data}"]
    linhas += [f"- {job}: {total}" for job, total in resumo.items()]
    linhas += ["", "O que verificar:", analise]

    arquivo = caminho(data, "relatorio.txt")
    arquivo.write_text("\n".join(linhas), encoding="utf-8")
    log.info("Relatório gerado em %s", arquivo)

executar_etapa("relatorio", main)