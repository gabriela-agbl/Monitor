import json
import sys
from datetime import date

from src.config import RAIZ


def obter_data() -> str:
    texto = sys.argv[1] if len(sys.argv) > 1 else date.today().isoformat()
    try:
        return date.fromisoformat(texto).isoformat()
    except ValueError as erro:
        raise ValueError(f"Data inválida: '{texto}'. Use AAAA-MM-DD.") from erro

def caminho(data: str, nome: str):
    pasta = RAIZ / "outputs" / data
    pasta.mkdir(parents=True, exist_ok=True)
    return pasta / nome

def salvar_json(data: str, nome: str, dados):
    texto = json.dumps(dados, ensure_ascii=False, indent=2)
    caminho(data, nome).write_text(texto, encoding="utf-8")

def ler_json(data: str, nome: str):
    arquivo = caminho(data, nome)
    if not arquivo.exists():
        raise FileNotFoundError(
            f"Arquivo não encontrado: {arquivo}. Rode a etapa anterior para {data}."
        )
    return json.loads(arquivo.read_text(encoding="utf-8"))