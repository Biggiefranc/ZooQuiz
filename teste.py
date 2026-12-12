from perguntas import buscar_perguntas, gerar_alternativas

perguntas = buscar_perguntas()

if perguntas:
    pergunta = perguntas[0]
    print(pergunta["enunciado"])

    for letra, opcao in gerar_alternativas(pergunta).items():
        print(f"{letra}) {opcao['texto']}")
        if opcao["id"] == pergunta["id_alternativa_correta"]:
            gabarito = letra

    print("Gabarito:", gabarito)
else:
    print("Nenhuma pergunta encontrada.")
