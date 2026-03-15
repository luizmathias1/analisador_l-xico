import json
import os
from unittest import case

def ler_json():
    output_path = os.path.join("results", "tokens.txt")
    with open(output_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["entries"]

def executarExpressao():
    print("\n=== Executar Expressâo ===")

    tokensObjs = ler_json()

    # Resultados é uma lista de objetos {resultado, memoria}, usados para operações especiais
    resultados = []

    for linha in tokensObjs:
        tokens = linha['tokens']
        pilha = []
        for token in tokens:
            if token in ["+", "-", "*", "/", "//", "%", "^"]:
                if len(pilha) >= 2:
                    b = pilha.pop()
                    a = pilha.pop()
                    match token:
                        case "+":
                            resultado = a + b
                            pilha.append(resultado)
                        case "-":
                            resultado = a - b
                            pilha.append(resultado)
                        case "*":
                            resultado = a * b
                            pilha.append(resultado)
                        case "/":
                            resultado = a / b
                            pilha.append(resultado)
                        case "//":
                            resultado = a // b
                            pilha.append(resultado)
                        case "%":
                            resultado = a % b
                            pilha.append(resultado)
                        case "^":
                            resultado = a ** b
                            pilha.append(resultado)
            elif token == "(" or token == ")": pass
            elif token == "RES":
                if len(pilha) >= 1:
                    n = int(pilha.pop())
                    idx = len(resultados) - n
                    if n <= 0 or idx < 0 or idx >= len(resultados):
                        resultado = 0
                    else:
                        resultado = resultados[idx]["resultado"]
                    pilha.append(resultado)
            else:
                try:
                    pilha.append(float(token))
                except ValueError:
                    # Cuida da memoria
                    print(f"Token desconhecido: {token}")

        if pilha:
            resultado = pilha.pop()
            print(f"Expressão: {linha['line']} -> Resultado: {resultado}")
            resultados.append({"resultado": resultado, "memoria": ''})
        else:
            print(f"Expressão: {linha['line']} -> Nenhum resultado calculado")
            resultados.append({"resultado": 0, "memoria": ''})