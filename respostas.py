
def validar_resposta(alternativa):
    alternativas_validas = ["A", "B", "C", "D"]

    alternativa = alternativa.strip().upper()

    if alternativa not in alternativas_validas:
        return None

    return alternativa


def verificar_resposta(alternativa, alternativas):
    alternativa = validar_resposta(alternativa)

    if alternativa is None:
        return None

    return alternativa == alternativas["correta"]


def exibir_resultado(alternativa, alternativas):
    alternativa = validar_resposta(alternativa)

    if alternativa is None:
        print("Alternativa inválida! Escolha A, B, C ou D.")
        return

    if verificar_resposta(alternativa, alternativas):
        print("Resposta correta!")
    else:
        letra_correta = alternativas["correta"]
        print("Resposta incorreta!")
        print(
            f"Resposta correta: {letra_correta} - "
            f"{alternativas[letra_correta]}"
        )
