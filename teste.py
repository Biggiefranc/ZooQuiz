from perguntas import buscar_perguntas, gerar_alternativas

perguntas = buscar_perguntas()

if perguntas:
    pergunta = perguntas[0]

    print(pergunta["enunciado"])
    alternativas = gerar_alternativas(pergunta)

    for letra in ["A", "B", "C", "D"]:
        print(f"{letra}) {alternativas[letra]}")

    print("Gabarito:", alternativas["correta"])
else:
    print("Nenhuma pergunta encontrada.")