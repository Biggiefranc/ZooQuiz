def validar_resposta(alternativa, letras="ABCD"):
    letra = alternativa.strip().upper()
    return letra if len(letra) == 1 and letra in letras else None
