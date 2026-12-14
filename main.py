"""Ponto de entrada do ZooQuiz. Aplicacao executada exclusivamente no terminal."""

from __future__ import annotations

from getpass import getpass
import sys

import mysql.connector

import arte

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
from expedicao import abrir_expedicoes
from perguntas import gerar_alternativas
from respostas import validar_resposta
from terminal import animar, avancar, estilo, gravura, grupos_menu, opcoes, prompt, secao, tela, texto

PERGUNTAS_POR_PARTIDA = 10
QUADROS_POR_LETRA = 3
# Depois da sétima letra, o nome inteiro permanece por seis quadros antes da troca.
FIM_ABERTURA = len("ZooQuiz") * QUADROS_POR_LETRA + 6


def _pausar() -> None:
    input(prompt("Enter · Voltar ao menu"))


def _obter_jogador(cadastrar=True) -> dict | None:
    while True:
        nome = input(prompt("Nome do jogador · 0 para voltar")).strip()
        if nome == "0":
            return None
        if not nome:
            texto("Digite um nome para continuar.")
            continue

        jogador = cadastrar_ou_buscar_usuario(nome) if cadastrar else buscar_usuario(nome)
        if jogador:
            return jogador
        texto("Perfil não encontrado ou nome inválido.")


def _buscar_perguntas_disponiveis(id_usuario: int) -> list[dict]:
    return listar_perguntas_disponiveis(id_usuario, PERGUNTAS_POR_PARTIDA)


def _mostrar_pergunta(pergunta, numero, total, modo):
    alternativas = gerar_alternativas(pergunta)
    niveis = {"Facil": "Fácil", "Medio": "Médio", "Dificil": "Difícil"}
    nivel = niveis.get(pergunta["dificuldade"], pergunta["dificuldade"])
    tela(f"Pergunta {numero} de {total}  ·  {nivel}", modo)
    # A ficha fechada só indica o avanço. A espécie aparece depois do palpite.
    gravura(arte.FICHA, cor="36", reservar_linhas=15 + len(alternativas))
    completos = (numero - 1) * 10 // total
    trilha = "=" * completos + ">" + "." * (9 - completos)
    if numero == total:
        chamada = "Última ficha do percurso"
    elif numero == 1:
        chamada = "Abra a primeira ficha"
    else:
        chamada = "Siga para a próxima pista"
    texto(f"[{trilha}]  {chamada}")
    print()
    texto(pergunta["enunciado"], destaque=True)
    print()
    opcoes({letra: opcao["texto"] for letra, opcao in alternativas.items()})
    return alternativas


def _ler_escolha(alternativas, mensagem="Sua resposta", oculta=False):
    while True:
        try:
            ler = getpass if oculta and sys.stdin.isatty() else input
            entrada = ler(prompt(f"{mensagem} · 0 para sair")).strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return None
        if entrada == "0":
            return None
        letra = validar_resposta(entrada, alternativas)
        if letra:
            return alternativas[letra]["id"]
        texto(f"Opção inválida. Digite {', '.join(alternativas)} ou 0.")


def _revelar(pergunta, alternativas, id_correta, texto_correto, resultado):
    tela(resultado, "ZooQuiz / Ficha revelada")
    gravura(arte.ESPECIES.get(pergunta["animal"], arte.BINOCULO), cor="32", reservar_linhas=18)
    texto(pergunta["enunciado"], destaque=True)

    letra = next((k for k, op in alternativas.items() if op["id"] == id_correta), None)
    secao("Resposta certa")
    texto(texto_correto, prefixo=f"[{letra}]  " if letra else "", destaque=True)

    if pergunta.get("explicacao"):
        secao("Por que essa resposta?")
        texto(pergunta["explicacao"])

    print()
    texto(f"{pergunta['animal']} · {pergunta['bioma']}", prefixo="Em campo  ")


def _gabarito(pergunta):
    correta = pergunta["id_alternativa_correta"]
    return next(op for op in pergunta["alternativas"] if op["id"] == correta)


def _treinar(perguntas):
    if not perguntas:
        texto("Nenhum erro com alternativa conhecida para revisar.")
        return
    acertos = respondidas = 0
    for numero, pergunta in enumerate(perguntas, 1):
        alternativas = _mostrar_pergunta(pergunta, numero, len(perguntas), "Revisão · Treino sem pontos")
        escolha = _ler_escolha(alternativas)
        if escolha is None:
            break
        correta = _gabarito(pergunta)
        acertou = escolha == correta["id"]
        respondidas += 1
        acertos += acertou
        resultado = "Agora você reconheceu a pista!" if acertou else "Vamos olhar a pista de perto"
        _revelar(pergunta, alternativas, correta["id"], correta["texto"], resultado)
        if numero < len(perguntas):
            avancar("Próxima pergunta")
    secao(f"Acertos na revisão: {acertos} de {respondidas}")


def _oferecer_revisao(perguntas):
    if perguntas and input(prompt("R · Revisar erros    Enter · Voltar")).strip().upper() == "R":
        _treinar(perguntas)
        _pausar()
    elif not perguntas:
        _pausar()


def jogar() -> None:
    tela("Quiz clássico")
    gravura(arte.LUPA)
    texto("Abra o caderno. Que pistas você reconhece hoje?")
    jogador = _obter_jogador()
    if jogador is None:
        return

    perguntas = _buscar_perguntas_disponiveis(jogador["id"])
    if not perguntas:
        texto("Não há perguntas novas disponíveis para este perfil.")
        _oferecer_revisao(listar_erros_usuario(jogador["id"]))
        return

    pontos_partida = acertos = respondidas = 0
    erros = []
    sequencia = 0
    total = len(perguntas)
    for numero, pergunta in enumerate(perguntas, 1):
        alternativas = _mostrar_pergunta(pergunta, numero, total, f"Quiz clássico · {jogador['nome']}")
        escolha = _ler_escolha(alternativas)
        if escolha is None:
            break

        try:
            tentativa = registrar_resposta_usuario(jogador["id"], pergunta["id"], escolha)
        except mysql.connector.Error as erro:
            texto(f"Não foi possível confirmar a gravação da resposta: {erro}")
            avancar("Ver resultado")
            break
        if tentativa is None:
            texto("Pergunta indisponível ou já respondida. A resposta não foi registrada.")
            avancar("Continuar")
            continue

        respondidas += 1
        pontos = tentativa["pontos"]
        pontos_partida += pontos
        if tentativa["acertou"]:
            acertos += 1
            sequencia += 1
            if sequencia >= 3:
                chamada = f"{sequencia} pistas decifradas em sequência!"
            elif erros and sequencia == 1:
                chamada = "Você reencontrou a trilha!"
            else:
                chamada = "Pista decifrada!"
            resultado = f"{chamada}  +{pontos} pontos"
        else:
            sequencia = 0
            erros.append(pergunta)
            resultado = "A pista apontava para outra resposta"
        _revelar(pergunta, alternativas, tentativa["id_correta"], tentativa["texto_correto"], resultado)
        secao(f"Placar da rodada · {pontos_partida} pontos")
        avancar("Próxima pergunta" if numero < total else "Ver resultado")

    tela("Resultado da rodada", f"Quiz clássico · {jogador['nome']}")
    if respondidas == total and acertos == total:
        animar(arte.TROFEU, arte.quadro_trofeu, 6, intervalo=0.09)
        texto("Caderno completo. Você decifrou todas as pistas!", destaque=True)
    elif respondidas:
        gravura(arte.GUIA)
        texto("De volta à base. Vamos conferir suas anotações.")
    texto(f"{pontos_partida} pontos", destaque=True)
    texto(f"Perguntas respondidas: {respondidas} de {total}")
    if respondidas:
        texto(f"Acertos: {acertos} de {respondidas}")
    _oferecer_revisao(erros)


def revisar_erros():
    tela("Revisar meus erros")
    gravura(arte.GUIA)
    jogador = _obter_jogador(cadastrar=False)
    if jogador:
        _treinar(listar_erros_usuario(jogador["id"]))
        _pausar()


def disputar():
    tela("Duelo local")
    gravura(arte.BINOCULO, cor="36")
    texto("Os dois respondem à mesma pergunta. As letras ficam ocultas até a revelação.")
    texto("O placar vale só para este duelo.")
    nomes = []
    for numero in (1, 2):
        nome = input(prompt(f"Jogador {numero} · Nome ou 0 para voltar")).strip()
        if nome == "0":
            return
        nomes.append(nome or f"Jogador {numero}")
    perguntas = listar_perguntas_disponiveis(limite=5)
    if not perguntas:
        texto("Nenhuma pergunta disponível.")
        _pausar()
        return
    placar = [0, 0]
    disputadas = 0
    for numero, pergunta in enumerate(perguntas, 1):
        alternativas = _mostrar_pergunta(pergunta, numero, len(perguntas), "ZooQuiz / Duelo local")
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
        _revelar(pergunta, alternativas, correta["id"], correta["texto"], "Resultado do confronto")
        secao("Placar do duelo")
        for i, escolha in enumerate(escolhas):
            ganhou = pergunta["pontuacao"] if escolha == correta["id"] else 0
            placar[i] += ganhou
            texto(f"{nomes[i]}   +{ganhou}   ·   {placar[i]} pontos")
        if numero < len(perguntas):
            avancar("Próximo confronto")
    if disputadas:
        secao("Empate!" if placar[0] == placar[1] else f"Vitória de {nomes[placar.index(max(placar))]}!")
    else:
        texto("Duelo encerrado antes da primeira questão completa.")
    _pausar()


def _selecionar(itens, mensagem):
    escolhas = {str(n): item for n, item in enumerate(itens, 1)}
    opcoes({n: item["nome"] for n, item in escolhas.items()})
    while True:
        opcao = input(prompt(f"{mensagem} · 0 para voltar")).strip()
        if opcao == "0":
            return None
        if opcao in escolhas:
            return escolhas[opcao]
        texto("Escolha um dos números da lista.")


def consultar_animais(id_bioma=None, bioma=None) -> None:
    animais = listar_animais(id_bioma)
    caminho = "Catálogo / Biomas" if bioma else "ZooQuiz / Catálogo"
    titulo = bioma["nome"] if bioma else "Animais"
    while True:
        tela(titulo, caminho)
        if bioma:
            texto(bioma.get("descricao") or "Sem descrição.")
            secao("Espécies neste bioma")
        if not animais:
            texto("Nenhum animal cadastrado nesta seleção.")
            avancar("Voltar")
            return
        animal = _selecionar(animais, "Escolha uma espécie")
        if not animal:
            return

        tela(animal["nome"], f"Catálogo / {titulo}")
        gravura(arte.ESPECIES.get(animal["nome"], arte.BINOCULO), cor="32")
        texto(animal.get("nome_cientifico") or "Nome científico desconhecido")
        secao("Habitat")
        texto(animal["nome_bioma"])
        secao("Sobre a espécie")
        texto(animal.get("descricao") or "Sem descrição.")
        acao = input(prompt("D · Minhas descobertas    Enter · Voltar")).strip().upper()
        if acao != "D":
            continue
        tela("Minhas descobertas", f"Catálogo / {animal['nome']}")
        jogador = _obter_jogador(cadastrar=False)
        if jogador:
            notas = listar_descobertas(jogador["id"], animal["id"])
            campo = ler_diario_campo(jogador["id"], animal["id"])
            tela(animal["nome"], f"Descobertas / {jogador['nome']}")
            if notas:
                secao("No quiz")
                for nota in notas:
                    texto(nota["descoberta"], prefixo="• ")
            if campo:
                secao("Em campo")
                for nota in campo:
                    texto(nota["texto"], prefixo="• ")
            if not (notas or campo):
                texto("Seu perfil ainda não tem descobertas sobre esta espécie.")
            avancar("Voltar ao catálogo")


def consultar_biomas() -> None:
    biomas = listar_biomas()
    while True:
        tela("Biomas", "ZooQuiz / Catálogo")
        if not biomas:
            texto("Nenhum bioma cadastrado.")
            _pausar()
            return
        bioma = _selecionar(biomas, "Escolha um bioma")
        if not bioma:
            return
        consultar_animais(bioma["id"], bioma)


def mostrar_ranking() -> None:
    tela("Pontos acumulados", "ZooQuiz / Ranking")
    gravura(arte.TROFEU, reservar_linhas=19)
    ranking = obter_ranking(10)
    if not ranking:
        texto("Ainda não há jogadores cadastrados.")
    for posicao, jogador in enumerate(ranking, start=1):
        texto(f"{jogador['nome']}  ·  {jogador['pontos']} pontos", prefixo=f"{posicao:>2}º  ")
    _pausar()


def _quadro_abertura(indice, passo):
    if passo == FIM_ABERTURA:
        return arte.CAPA[indice]
    return arte.quadro_capa(*arte.MODELOS_CAPA[indice], passo / QUADROS_POR_LETRA, estilo)


def menu_principal() -> None:
    estreia = True
    while True:
        tela("Menu principal", "Caderno de campo")
        animar(arte.CAPA, _quadro_abertura, FIM_ABERTURA, intervalo=0.07,
               cor=None, reservar_linhas=13, movimento=estreia)
        estreia = False
        grupos_menu((
            ("Jogar", {"1": "Quiz clássico", "6": "Duelo local a dois", "7": "Expedições"}),
            ("Consultar", {"2": "Animais", "3": "Biomas"}),
            ("Meu progresso", {"4": "Pontos acumulados", "5": "Revisar meus erros"}),
        ))
        print()
        opcoes({"0": "Sair"})
        while True:
            opcao = input(prompt("Escolha uma opção")).strip()
            if opcao in {"0", "1", "2", "3", "4", "5", "6", "7"}:
                break
            texto("Escolha um dos números do menu.")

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
                tela("Expedições")
                gravura(arte.ACAMPAMENTO, cor="32")
                texto("A base tem novas saídas no mapa. Qual nome vai na capa do caderno?")
                jogador = _obter_jogador()
                if jogador:
                    abrir_expedicoes(jogador)
            elif opcao == "0":
                texto("Até a próxima trilha!")
                break
        except mysql.connector.Error as erro:
            print(f"\nErro ao acessar o MySQL: {erro}")
            print("Confira o serviço MySQL e as credenciais do arquivo .env.")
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
        print("Não foi possivel conectar ao MySQL.")
        print(f"Detalhes: {erro}")
        print("Verifique o MySQL em execucao e as variaveis do arquivo .env.")
        return

    try:
        menu_principal()
    except (EOFError, KeyboardInterrupt):
        texto("Até a próxima trilha!")


if __name__ == "__main__":
    main()
