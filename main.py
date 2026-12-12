"""Ponto de entrada do ZooQuiz. Aplicacao executada exclusivamente no terminal."""

from __future__ import annotations

import mysql.connector

from conexao import abrir_cursor
from database import (
    cadastrar_ou_buscar_usuario,
    listar_animais,
    listar_biomas,
    listar_perguntas_disponiveis,
    obter_ranking,
    registrar_resposta_usuario,
)
from perguntas import gerar_alternativas
from respostas import validar_resposta

PERGUNTAS_POR_PARTIDA = 10


def _pausar() -> None:
    input("\nPressione ENTER para voltar ao menu...")


def _titulo(texto: str) -> None:
    print("\n" + "=" * 54)
    print(texto.center(54))
    print("=" * 54)


def _obter_jogador() -> dict | None:
    while True:
        nome = input("Nome do jogador (ou 0 para voltar): ").strip()
        if nome == "0":
            return None
        if not nome:
            print("O nome nao pode ficar vazio.")
            continue

        jogador = cadastrar_ou_buscar_usuario(nome)
        if jogador:
            print(f"\nBem-vindo(a), {jogador['nome']}!")
            return jogador
        print("Nao foi possivel cadastrar ou localizar esse jogador.")


def _buscar_perguntas_disponiveis(id_usuario: int) -> list[dict]:
    return listar_perguntas_disponiveis(id_usuario, PERGUNTAS_POR_PARTIDA)


def jogar() -> None:
    _titulo("NOVA PARTIDA - ZOOQUIZ")
    jogador = _obter_jogador()
    if jogador is None:
        return

    perguntas = _buscar_perguntas_disponiveis(jogador["id"])
    if not perguntas:
        print("Nao ha perguntas novas disponiveis para este jogador.")
        print("O historico de respostas foi preservado.")
        _pausar()
        return

    pontos_partida = 0
    acertos = 0
    total = len(perguntas)
    apresentadas = 0

    print(f"\nA partida tera {total} pergunta(s).")
    print("Digite a letra da alternativa. Digite 0 para encerrar a partida.\n")

    for numero, pergunta in enumerate(perguntas, start=1):
        apresentadas += 1
        alternativas = gerar_alternativas(pergunta)
        _titulo(f"PERGUNTA {numero}/{total}")
        print(f"Animal: {pergunta['animal']}")
        print(f"Biomas cadastrados: {pergunta['bioma']}")
        print(f"Dificuldade: {pergunta.get('dificuldade', 'Nao informada')}")
        print(f"\n{pergunta['enunciado']}\n")

        for letra, opcao in alternativas.items():
            print(f"  {letra}) {opcao['texto']}")

        while True:
            resposta = input("\nSua resposta: ").strip()
            if resposta == "0":
                print("Partida encerrada pelo jogador.")
                break
            resposta = validar_resposta(resposta, alternativas)
            if resposta is not None:
                break
            print(f"Opcao invalida. Digite {', '.join(alternativas)} ou 0.")

        if resposta == "0":
            break

        try:
            tentativa = registrar_resposta_usuario(
                jogador["id"], pergunta["id"], alternativas[resposta]["id"]
            )
        except mysql.connector.Error as erro:
            print(f"\nNao foi possivel salvar a resposta no MySQL: {erro}")
            print("A partida foi interrompida para evitar perda de consistencia.")
            break

        if tentativa is None:
            print("Esta resposta nao foi registrada (pode ja existir no historico).")
            continue

        pontos = tentativa["pontos"]
        pontos_partida += pontos
        if tentativa["acertou"]:
            acertos += 1
            print(f"\nResposta correta! +{pontos} ponto(s).")
        else:
            correta = next(
                (letra for letra, opcao in alternativas.items() if opcao["id"] == tentativa["id_correta"]),
                None,
            )
            print("\nResposta incorreta.")
            gabarito = tentativa["texto_correto"]
            if correta is not None:
                gabarito = f"{correta}) {gabarito}"
            print(f"Resposta certa: {gabarito}")

        print(f"Pontuacao nesta partida: {pontos_partida}")

    _titulo("RESULTADO DA PARTIDA")
    print(f"Jogador: {jogador['nome']}")
    print(f"Acertos: {acertos}")
    print(f"Perguntas apresentadas: {apresentadas}")
    print(f"Pontos conquistados nesta partida: {pontos_partida}")
    print("As respostas registradas foram salvas no MySQL.")
    _pausar()


def consultar_animais() -> None:
    _titulo("ANIMAIS E SEUS BIOMAS")
    animais = listar_animais()
    if not animais:
        print("Nenhum animal cadastrado.")
        _pausar()
        return

    for animal in animais:
        cientifico = animal.get("nome_cientifico") or "Nao informado"
        descricao = animal.get("descricao") or "Sem descricao."
        print(f"\n{animal['nome']} ({cientifico})")
        print(f"Biomas: {animal['nome_bioma']}")
        print(f"Descricao: {descricao}")
    _pausar()


def consultar_biomas() -> None:
    _titulo("BIOMAS CADASTRADOS")
    biomas = listar_biomas()
    if not biomas:
        print("Nenhum bioma cadastrado.")
    else:
        for bioma in biomas:
            print(f"\n{bioma['id']} - {bioma['nome']}")
            print(bioma.get("descricao") or "Sem descricao.")
    _pausar()


def mostrar_ranking() -> None:
    _titulo("RANKING GERAL")
    ranking = obter_ranking(10)
    if not ranking:
        print("Ainda nao ha jogadores cadastrados.")
    else:
        for posicao, jogador in enumerate(ranking, start=1):
            print(f"{posicao:>2}º - {jogador['nome']}: {jogador['pontos']} ponto(s)")
    _pausar()


def menu_principal() -> None:
    while True:
        _titulo("ZOOQUIZ - CONHECENDO OS ANIMAIS")
        print("1 - Iniciar partida")
        print("2 - Consultar animais")
        print("3 - Consultar biomas")
        print("4 - Ver ranking")
        print("0 - Sair")
        opcao = input("\nEscolha uma opcao: ").strip()

        try:
            if opcao == "1":
                jogar()
            elif opcao == "2":
                consultar_animais()
            elif opcao == "3":
                consultar_biomas()
            elif opcao == "4":
                mostrar_ranking()
            elif opcao == "0":
                print("\nObrigado por jogar ZooQuiz!")
                break
            else:
                print("Opcao invalida. Tente novamente.")
        except mysql.connector.Error as erro:
            print(f"\nErro ao acessar o MySQL: {erro}")
            print("Confira o servico MySQL e as credenciais do arquivo .env.")
            _pausar()
        except (KeyError, TypeError) as erro:
            print(f"\nOs dados retornados pelo banco nao estao no formato esperado: {erro}")
            _pausar()


def main() -> None:
    try:
        # Verifica a conexao antes de exibir o menu.
        with abrir_cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
    except mysql.connector.Error as erro:
        print("Nao foi possivel conectar ao MySQL.")
        print(f"Detalhes: {erro}")
        print("Verifique o MySQL em execucao e as variaveis do arquivo .env.")
        return

    menu_principal()


if __name__ == "__main__":
    main()
