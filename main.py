"""Ponto de entrada do ZooQuiz. Aplicacao executada exclusivamente no terminal."""

from __future__ import annotations

from getpass import getpass
import sys

import mysql.connector

from conexao import abrir_cursor
from database import (
    buscar_usuario,
    cadastrar_ou_buscar_usuario,
    listar_descobertas,
    listar_erros_usuario,
    ler_diario_campo,
    listar_animais,
    listar_biomas,
    listar_perguntas_disponiveis,
    obter_ranking,
    registrar_resposta_usuario,
)
from expedicao import expedicao_cerrado
from perguntas import gerar_alternativas
from respostas import validar_resposta

PERGUNTAS_POR_PARTIDA = 10


def _pausar() -> None:
    input("\nPressione ENTER para voltar ao menu...")


def _titulo(texto: str) -> None:
    print("\n" + "=" * 54)
    print(texto.center(54))
    print("=" * 54)


def _obter_jogador(cadastrar=True) -> dict | None:
    while True:
        nome = input("Nome do jogador (ou 0 para voltar): ").strip()
        if nome == "0":
            return None
        if not nome:
            print("O nome nao pode ficar vazio.")
            continue

        jogador = cadastrar_ou_buscar_usuario(nome) if cadastrar else buscar_usuario(nome)
        if jogador:
            print(f"\nBem-vindo(a), {jogador['nome']}!")
            return jogador
        print("Perfil não encontrado ou nome inválido.")


def _buscar_perguntas_disponiveis(id_usuario: int) -> list[dict]:
    return listar_perguntas_disponiveis(id_usuario, PERGUNTAS_POR_PARTIDA)


def _mostrar_pergunta(pergunta, numero, total):
    alternativas = gerar_alternativas(pergunta)
    _titulo(f"PERGUNTA {numero}/{total}")
    print(f"Dificuldade: {pergunta['dificuldade']}")
    print(f"\n{pergunta['enunciado']}\n")
    for letra, opcao in alternativas.items():
        print(f"  {letra}) {opcao['texto']}")
    return alternativas


def _ler_escolha(alternativas, mensagem="Sua resposta", oculta=False):
    while True:
        try:
            ler = getpass if oculta and sys.stdin.isatty() else input
            entrada = ler(f"\n{mensagem} (0 para sair): ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return None
        if entrada == "0":
            return None
        letra = validar_resposta(entrada, alternativas)
        if letra:
            return alternativas[letra]["id"]
        print(f"Opção inválida. Digite {', '.join(alternativas)} ou 0.")


def _revelar(pergunta, alternativas, id_correta, texto_correto):
    letra = next((k for k, op in alternativas.items() if op["id"] == id_correta), None)
    gabarito = f"{letra}) {texto_correto}" if letra else texto_correto
    print(f"Resposta certa: {gabarito}")
    if pergunta.get("explicacao"):
        print(pergunta["explicacao"])
    print(f"Animal: {pergunta['animal']} | Biomas: {pergunta['bioma']}")


def _gabarito(pergunta):
    correta = pergunta["id_alternativa_correta"]
    return next(op for op in pergunta["alternativas"] if op["id"] == correta)


def _treinar(perguntas):
    if not perguntas:
        print("Nenhum erro com alternativa conhecida para revisar.")
        return
    _titulo("REVISÃO DOS ERROS")
    print("Treine à vontade. A revisão não soma pontos ao ranking.")
    acertos = respondidas = 0
    for numero, pergunta in enumerate(perguntas, 1):
        alternativas = _mostrar_pergunta(pergunta, numero, len(perguntas))
        escolha = _ler_escolha(alternativas)
        if escolha is None:
            break
        correta = _gabarito(pergunta)
        acertou = escolha == correta["id"]
        respondidas += 1
        acertos += acertou
        print("Acertou na revisão!" if acertou else "Vamos rever essa ideia.")
        _revelar(pergunta, alternativas, correta["id"], correta["texto"])
    print(f"Acertos na revisão: {acertos} de {respondidas}.")


def _oferecer_revisao(perguntas):
    if perguntas and input("Digite R para revisar seus erros ou ENTER para voltar: ").strip().upper() == "R":
        _treinar(perguntas)
        _pausar()
    elif not perguntas:
        _pausar()


def jogar() -> None:
    _titulo("NOVA PARTIDA - ZOOQUIZ")
    jogador = _obter_jogador()
    if jogador is None:
        return

    perguntas = _buscar_perguntas_disponiveis(jogador["id"])
    if not perguntas:
        print("Não há perguntas novas disponíveis para este perfil.")
        _oferecer_revisao(listar_erros_usuario(jogador["id"]))
        return

    pontos_partida = acertos = respondidas = 0
    erros = []
    total = len(perguntas)
    print(f"\nA partida terá {total} pergunta(s).")
    for numero, pergunta in enumerate(perguntas, 1):
        alternativas = _mostrar_pergunta(pergunta, numero, total)
        escolha = _ler_escolha(alternativas)
        if escolha is None:
            print("Partida encerrada pelo jogador.")
            break

        try:
            tentativa = registrar_resposta_usuario(jogador["id"], pergunta["id"], escolha)
        except mysql.connector.Error as erro:
            print(f"Não foi possível confirmar a gravação da resposta: {erro}")
            break
        if tentativa is None:
            print("Pergunta indisponível ou já respondida. A resposta não foi registrada.")
            continue

        respondidas += 1
        pontos = tentativa["pontos"]
        pontos_partida += pontos
        if tentativa["acertou"]:
            acertos += 1
            print(f"Resposta correta! +{pontos} ponto(s).")
        else:
            erros.append(pergunta)
            print("Resposta incorreta.")
        _revelar(pergunta, alternativas, tentativa["id_correta"], tentativa["texto_correto"])
        print(f"Pontuação nesta partida: {pontos_partida}")

    _titulo("RESULTADO DA PARTIDA")
    print(f"Jogador: {jogador['nome']}")
    print(f"Perguntas respondidas: {respondidas} de {total}")
    if respondidas:
        print(f"Acertos: {acertos} de {respondidas}")
        print("As respostas registradas foram salvas.")
    print(f"Pontos conquistados nesta partida: {pontos_partida}")
    _oferecer_revisao(erros)


def revisar_erros():
    jogador = _obter_jogador(cadastrar=False)
    if jogador:
        _treinar(listar_erros_usuario(jogador["id"]))
        _pausar()


def disputar():
    _titulo("DUELO LOCAL")
    print("Dois jogadores, as mesmas perguntas. As letras digitadas ficam ocultas no terminal.")
    print("O placar vale só para este duelo.")
    nomes = []
    for numero in (1, 2):
        nome = input(f"Nome do jogador {numero} (0 para voltar): ").strip()
        if nome == "0":
            return
        nomes.append(nome or f"Jogador {numero}")
    perguntas = listar_perguntas_disponiveis(limite=5)
    if not perguntas:
        print("Nenhuma pergunta disponível.")
        _pausar()
        return
    placar = [0, 0]
    disputadas = 0
    for numero, pergunta in enumerate(perguntas, 1):
        alternativas = _mostrar_pergunta(pergunta, numero, len(perguntas))
        escolhas = []
        for nome in nomes:
            escolha = _ler_escolha(alternativas, f"{nome}, digite sua letra", oculta=True)
            if escolha is None:
                break
            escolhas.append(escolha)
        if len(escolhas) < 2:
            break
        disputadas += 1
        correta = _gabarito(pergunta)
        _revelar(pergunta, alternativas, correta["id"], correta["texto"])
        for i, escolha in enumerate(escolhas):
            ganhou = pergunta["pontuacao"] if escolha == correta["id"] else 0
            placar[i] += ganhou
            print(f"{nomes[i]}: +{ganhou} | Total: {placar[i]}")
    if disputadas:
        print("Empate!" if placar[0] == placar[1] else f"Vitória de {nomes[placar.index(max(placar))]}!")
    else:
        print("Duelo encerrado antes da primeira questão completa.")
    _pausar()


def _selecionar(itens, mensagem):
    for numero, item in enumerate(itens, 1):
        print(f"{numero} - {item['nome']}")
    while True:
        opcao = input(f"{mensagem} (0 para voltar): ").strip()
        if opcao == "0":
            return None
        if opcao in {str(i) for i in range(1, len(itens) + 1)}:
            return itens[int(opcao) - 1]
        print("Escolha um dos números da lista.")


def consultar_animais(id_bioma=None) -> None:
    _titulo("CATÁLOGO DE ANIMAIS")
    animais = listar_animais(id_bioma)
    if not animais:
        print("Nenhum animal cadastrado nesta seleção.")
        _pausar()
        return
    while animal := _selecionar(animais, "Escolha uma espécie"):
        print(f"\n{animal['nome']} ({animal.get('nome_cientifico') or 'Nome científico desconhecido'})")
        print(animal.get("descricao") or "Sem descrição.")
        print(f"Biomas: {animal['nome_bioma']}")
        if input("Digite D para ver suas descobertas ou ENTER para voltar: ").strip().upper() == "D":
            jogador = _obter_jogador(cadastrar=False)
            if jogador:
                notas = listar_descobertas(jogador["id"], animal["id"])
                campo = ler_diario_campo(jogador["id"], animal["id"])
                if notas or campo:
                    print(f"Descobertas de {jogador['nome']}:")
                    for nota in notas:
                        print(f"  • {nota['descoberta']}")
                    for nota in campo:
                        print(f"  • Campo · {nota['titulo']} — {nota['texto']}")
                else:
                    print("Seu perfil ainda não tem descobertas sobre esta espécie.")


def consultar_biomas() -> None:
    _titulo("BIOMAS")
    biomas = listar_biomas()
    if not biomas:
        print("Nenhum bioma cadastrado.")
        _pausar()
        return
    while bioma := _selecionar(biomas, "Escolha um bioma"):
        print(f"\n{bioma['nome']} — {bioma.get('descricao') or 'Sem descrição.'}")
        consultar_animais(bioma["id"])


def mostrar_ranking() -> None:
    _titulo("RANKING — PONTOS ACUMULADOS")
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
        print("4 - Ver pontos acumulados")
        print("5 - Revisar meus erros")
        print("6 - Duelo local para dois jogadores")
        print("7 - Expedição no Cerrado e diário de campo")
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
            elif opcao == "5":
                revisar_erros()
            elif opcao == "6":
                disputar()
            elif opcao == "7":
                jogador = _obter_jogador()
                if jogador:
                    expedicao_cerrado(jogador)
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

    try:
        menu_principal()
    except (EOFError, KeyboardInterrupt):
        print("\nObrigado por jogar ZooQuiz!")


if __name__ == "__main__":
    main()
