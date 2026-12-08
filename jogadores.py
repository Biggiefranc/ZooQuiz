
from datetime import datetime


# ==========================================
# GERENCIAMENTO DE JOGADORES
# ==========================================

jogadores = []


# ==========================================
# CADASTRAR JOGADOR
# ==========================================

def cadastrar_jogador():
    nome = input("Digite seu nome: ").strip()

    if not nome:
        print("O nome não pode ficar vazio!")
        return None

    for jogador in jogadores:
        if jogador["nome"].casefold() == nome.casefold():
            print("Este jogador já está cadastrado!")
            return jogador

    novo_id = len(jogadores) + 1

    jogador = {
        "id": novo_id,
        "nome": nome,
        "pontuacao": 0,
        "partidas": []
    }

    jogadores.append(jogador)

    print("\nJogador cadastrado com sucesso!")
    print("ID:", jogador["id"])
    print("Nome:", jogador["nome"])

    return jogador


# ==========================================
# IDENTIFICAR JOGADOR
# ==========================================

def identificar_jogador():
    nome = input("Digite seu nome para entrar: ").strip()

    for jogador in jogadores:
        if jogador["nome"].casefold() == nome.casefold():

            print("\nJogador identificado!")
            print("ID:", jogador["id"])
            print("Nome:", jogador["nome"])

            return jogador

    print("Jogador não encontrado!")
    return None


# ==========================================
# REGISTRAR PARTIDA
# ==========================================

def registrar_partida(jogador, acertos, total_perguntas):

    if jogador not in jogadores:
        print("Jogador não encontrado!")
        return

    if total_perguntas <= 0 or acertos < 0 or acertos > total_perguntas:
        print("Dados da partida inválidos!")
        return

    pontos = acertos * 10

    partida = {
        "data": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "acertos": acertos,
        "total_perguntas": total_perguntas,
        "pontos": pontos
    }

    jogador["partidas"].append(partida)
    jogador["pontuacao"] += pontos

    print("\nPartida registrada com sucesso!")
    print("Acertos:", acertos)
    print("Pontuação:", pontos)


# ==========================================
# CONSULTAR HISTÓRICO
# ==========================================

def consultar_historico():
    jogador = identificar_jogador()

    if jogador is None:
        return

    print("\n===== HISTÓRICO DE PARTIDAS =====")
    print("Jogador:", jogador["nome"])

    if not jogador["partidas"]:
        print("Nenhuma partida registrada.")
        return

    for numero, partida in enumerate(jogador["partidas"], 1):

        print(f"\nPartida {numero}")
        print("Data:", partida["data"])
        print("Acertos:", partida["acertos"])
        print("Perguntas:", partida["total_perguntas"])
        print("Pontuação:", partida["pontos"])

    print("\nPontuação total:", jogador["pontuacao"])


# ==========================================
# MOSTRAR RANKING
# ==========================================

def mostrar_ranking():

    if not jogadores:
        print("Nenhum jogador cadastrado.")
        return

    ranking = sorted(
        jogadores,
        key=lambda jogador: jogador["pontuacao"],
        reverse=True
    )

    print("\n========== RANKING ZOOQUIZ ==========")

    for posicao, jogador in enumerate(ranking, 1):

        print(f"\n{posicao}º lugar: {jogador['nome']}")
        print("Pontos:", jogador["pontuacao"])
        print("Partidas:", len(jogador["partidas"]))


# ==========================================
# MENU DO MÓDULO
# ==========================================

def menu():

    while True:

        print("\n========== ZOOQUIZ ==========")
        print("1 - Cadastrar jogador")
        print("2 - Identificar jogador")
        print("3 - Registrar partida")
        print("4 - Consultar histórico")
        print("5 - Mostrar ranking")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_jogador()

        elif opcao == "2":
            identificar_jogador()

        elif opcao == "3":

            jogador = identificar_jogador()

            if jogador is not None:
                try:
                    acertos = int(input("Quantidade de acertos: "))
                    total = int(input("Total de perguntas: "))

                    registrar_partida(
                        jogador,
                        acertos,
                        total
                    )

                except ValueError:
                    print("Digite apenas números inteiros!")

        elif opcao == "4":
            consultar_historico()

        elif opcao == "5":
            mostrar_ranking()

        elif opcao == "0":
            print("Encerrando o módulo de jogadores...")
            break

        else:
            print("Opção inválida!")


# ==========================================
# EXECUÇÃO INDEPENDENTE
# ==========================================

if __name__ == "__main__":
    menu()
