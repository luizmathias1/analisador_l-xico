# Gerar o código assembly a partir do tokens.txt
# Implementar lerArquivo() para ler o arquivo tokens.txt e gerar o código assembly ARMv7.

import json
import os

def ler_tokens_txt(caminho=None):
    """Lê o arquivo JSON gerado em results/tokens.txt e retorna a lista de entradas.

    Se `caminho` for None, usa o caminho padrão "results/tokens.txt".
    """
    if caminho is None:
        caminho = os.path.join("results", "tokens.txt")

    with open(caminho, "r", encoding="utf-8") as f:
        dados = json.load(f)

    print(f"Arquivo '{caminho}' lido com sucesso. Total de entradas: {len(dados.get('entries', []))}")
    return dados.get("entries", [])


def lerArquivo(nomeArquivo):
    with open(nomeArquivo, 'r', encoding='utf-8') as f:
        dados = json.load(f)

    print(f"Arquivo '{nomeArquivo}' lido com sucesso. Total de entradas: {len(dados['entries'])}")
    return dados["entries"]

def geraAssembly(tokens):
    assembly = []