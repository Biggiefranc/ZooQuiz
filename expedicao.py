"""Menu e regras das expedições. As descobertas são salvas durante a saída."""

from dataclasses import dataclass, field
from random import choice

import arte
from database import anotar_campo, ler_diario_campo, listar_encontros_campo, listar_rotas_concluidas
from roteiros_campo import ROTAS
from terminal import animar, avancar, gravura, opcoes, prompt, secao, tela, texto


class VoltarDaTrilha(Exception):
    """O jogador escolheu voltar em um dos encontros."""


def _escolher(escolhas):
    print()
    opcoes(escolhas)
    while True:
        escolha = input(prompt("Escolha · 0 para voltar")).strip().lower()
        if escolha == "0":
            raise VoltarDaTrilha
        if escolha in escolhas:
            return escolha
        texto("Escolha um dos números disponíveis.")


def _anotar(jogador, encontro, chave, observacao):
    anotar_campo(jogador, encontro, chave, observacao)
    texto(observacao, prefixo="• ")


def _primeira_observacao(jogador, encontro, titulo, caminho):
    acoes = {
        "1": "Examinar a silhueta na foto",
        "2": "Ler as anotações sobre os frutos na trilha",
        "3": "Abrir o guia de espécies do Cerrado",
        "4": "Registrar minha hipótese",
    }
    pistas = {
        "1": ("silhueta", "Na foto, as pernas são longas e finas. O dorso passa acima do capim."),
        "2": ("frutos", "Sob a lobeira, a sequência da câmera mostra o animal mordendo um fruto caído."),
        "3": ("guia", "Comparei as fichas. A do lobo-guará destaca as pernas longas e a fruta-do-lobo. "
                      "A do tamanduá-bandeira destaca o focinho alongado e a busca por formigas e cupins."),
    }
    vistas = []
    primeiro_disparo = True
    aviso = ""
    while True:
        tela(titulo, caminho)
        if vistas:
            desenhos = {"1": arte.SILHUETA, "2": arte.FRUTOS, "3": arte.GUIA}
            gravura(desenhos[vistas[-1]], reservar_linhas=15)
        else:
            animar(arte.CAMERA, arte.quadro_camera, 6, cor="36", movimento=primeiro_disparo)
            primeiro_disparo = False
            texto("06h14. O capim se abre. Clique! Quando o animal sai do quadro, a câmera já gravou três imagens. "
                  "A cabeça ficou de fora. Por onde você começa?")
        if vistas:
            secao("Evidências no diário")
            for n in vistas:
                texto(pistas[n][1], prefixo="• ")
        if aviso:
            print()
            texto(aviso)
        restantes = 2 - len(vistas)
        secao(("Escolha até duas evidências", "Resta uma consulta", "Hora de cruzar as pistas")[len(vistas)])
        disponiveis = {n: acao for n, acao in acoes.items() if n == "4" or (restantes and n not in vistas)}
        escolha = _escolher(disponiveis)
        if escolha == "4":
            if "1" in vistas or "2" in vistas:
                break
            aviso = "Examine a foto ou os frutos para sustentar a hipótese com uma observação da trilha."
        else:
            chave, observacao = pistas[escolha]
            anotar_campo(jogador, encontro, chave, observacao)
            vistas.append(escolha)
            aviso = ""

    tela("Registrar hipótese", caminho)
    for n in vistas:
        texto(pistas[n][1], prefixo="• ")
    provas = {n: acoes[n] for n in vistas if n != "3"}
    if len(provas) == 2:
        secao("Qual observação você vai citar no registro?")
        base = _escolher(provas)
    else:
        base = next(iter(provas))
    secao("Que espécie explica sua observação?")
    revisada = False
    while _escolher({"1": "Tamanduá-bandeira", "2": "Lobo-guará"}) != "2":
        revisada = True
        if base == "1":
            texto("O guia volta à foto. A silhueta tem as pernas altas e finas de um canídeo. Reveja sua hipótese.")
        else:
            texto("O guia destaca a mordida no fruto. A dieta de formigas e cupins do tamanduá "
                  "não explica bem esta cena. Reveja sua hipótese.")
    fundamento = "pela silhueta na foto" if base == "1" else "pela alimentação na trilha"
    secao("Lobo-guará identificado")
    gravura(arte.ESPECIES["Lobo-guará"], cor="32", reservar_linhas=20)
    if revisada:
        _anotar(jogador, encontro, "revisao-" + pistas[base][0],
                f"Revi a hipótese do tamanduá {fundamento} e reconheci o lobo-guará.")
    _anotar(jogador, encontro, "identificacao-" + pistas[base][0], f"Identifiquei o lobo-guará {fundamento}.")
    return base


def _sementes(jogador, encontro, titulo, caminho, base):
    rever = False
    while True:
        tela(titulo, caminho)
        gravura(arte.SEMENTES, reservar_linhas=19)
        if base == "1":
            texto("Você guarda a foto das pernas compridas. Mais adiante, a equipe separou duas amostras.")
        else:
            texto("Do fruto mordido à curva da trilha, você segue o caminho das sementes. Duas fichas esperam na prancheta.")
        secao("Hipótese da equipe")
        texto("O lobo-guará transporta sementes para longe da planta de origem.")
        secao("Observações na trilha")
        texto("À sombra da lobeira, há um fruto aberto com sementes no chão.", prefixo="A · ")
        texto("Adiante na trilha, a câmera registra o lobo defecando. A amostra contém sementes de lobeira.",
              prefixo="B · ")
        if rever:
            secao("Pista do guia")
            texto("O fruto também poderia ter caído da árvore. Procure o registro que reúne "
                  "o transportador e as sementes em outro ponto.")
        secao("Qual ficha sustenta a hipótese de transporte?")
        if _escolher({"1": "Enviar a ficha A", "2": "Enviar a ficha B"}) == "2":
            break
        rever = True
    secao("Registro no diário")
    _anotar(jogador, encontro, "dispersao",
            "Liguei as sementes na amostra ao lobo observado longe da lobeira. Isso sustenta a dispersão.")


def _corredor(jogador, encontro, titulo, caminho):
    escolha = ""
    observacao = ""
    while True:
        tela(titulo, caminho)
        texto("Duas manchas de mata usadas pela onça-pintada estão separadas por uma clareira. "
              "A equipe pode restaurar uma faixa de vegetação.")
        secao("Prévia da intervenção" if observacao else "Mapa da reserva")
        gravura(arte.mapa_reserva(escolha), cor="32", reservar_linhas=15)
        if observacao:
            texto(observacao)
            texto("Você pode reposicionar a faixa antes do plantio.")
        secao("Onde colocar a passagem entre as matas?")
        escolha = _escolher({
            "1": "Alargar a borda da mata oeste",
            "2": "Plantar uma faixa ao longo da borda da mata leste",
            "3": "Ligar as bordas das duas matas através da clareira",
        })
        if escolha == "3":
            secao("Passagem restaurada")
            animar(arte.mapa_reserva("3"), lambda i, passo: arte.mapa_reserva("3", passo / 2)[i],
                   8, intervalo=0.085, cor="32")
            _anotar(jogador, encontro, "corredor",
                    "Tracei um corredor de vegetação entre os fragmentos. O mapa agora oferece "
                    "uma rota contínua de cobertura para as onças.")
            return
        lado = "oeste" if escolha == "1" else "leste"
        observacao = f"No mapa, ampliar a borda {lado} aumentou a área de cobertura, mas deixou a clareira no caminho."
        anotar_campo(jogador, encontro, "borda-" + lado, observacao)


def mostrar_diario(id_usuario):
    tela("Diário de campo", "ZooQuiz / Expedições")
    gravura(arte.GUIA)
    notas = ler_diario_campo(id_usuario)
    if not notas:
        texto("Seu diário está em branco. Examine uma pista na trilha para fazer seu primeiro registro.")
    por_encontro = {}
    for nota in notas:
        por_encontro.setdefault((nota["bioma"], nota["titulo"]), []).append(nota["texto"])
    for (bioma, titulo), observacoes in por_encontro.items():
        secao(f"{bioma} · {titulo}")
        for observacao in observacoes:
            texto(observacao, prefixo="• ")


FOLEGO_MAXIMO = 4
CARTAS = {
    "garrafa": ("Garrafa de água", "Recupere até 2 de fôlego."),
    "bussola": ("Bússola", "Faça a próxima ação detalhada sem gastar fôlego."),
    "binoculo": ("Binóculo", "Nesta parada, registre as duas observações pagando só pela ação escolhida."),
}


@dataclass
class Saida:
    folego: int = 3
    detalhadas: int = 0
    cartas: list[str] = field(default_factory=list)
    bussola: bool = False
    binoculo: bool = False


def _opcoes_cartas(cartas):
    return {str(i): f"{CARTAS[carta][0]} · {CARTAS[carta][1]}" for i, carta in enumerate(cartas, 1)}


def _preparar(rota):
    tela("Prepare a mochila", rota.titulo)
    texto(rota.convite)
    secao("Escolha duas cartas para a saída")
    texto("Cada carta vale uma vez. O fôlego paga observações detalhadas. Sempre há uma ação que você pode fazer de graça.")
    saida = Saida()
    disponiveis = list(CARTAS)
    for _ in range(2):
        indice = int(_escolher(_opcoes_cartas(disponiveis))) - 1
        carta = disponiveis.pop(indice)
        saida.cartas.append(carta)
        texto(f"{CARTAS[carta][0]} na mochila.")
        print()
    return saida


def _usar_carta(saida):
    secao("Mochila")
    try:
        escolha = _escolher(_opcoes_cartas(saida.cartas))
    except VoltarDaTrilha:
        return ""
    carta = saida.cartas[int(escolha) - 1]
    if carta == "garrafa":
        if saida.folego == FOLEGO_MAXIMO:
            return "Ainda há fôlego de sobra. A garrafa fica guardada."
        saida.folego = min(FOLEGO_MAXIMO, saida.folego + 2)
    elif carta == "bussola":
        if saida.bussola:
            return "Você já tem a direção da próxima investigação. Guarde esta bússola."
        saida.bussola = True
    else:
        if saida.binoculo:
            return "O binóculo já está preparado para esta parada."
        saida.binoculo = True
    saida.cartas.remove(carta)
    return f"{CARTAS[carta][0]} em uso. {CARTAS[carta][1]}"


def _intervalo(rota, saida):
    tela("Uma pausa na trilha", rota.titulo)
    chegada, ganho = choice((
        ("O rádio indica um ponto de apoio com sombra. Dá para guardar o caderno um minuto.", 2),
        ("O céu escurece por alguns minutos. A equipe estaciona debaixo de um abrigo.", 1),
        ("A equipe vizinha deixou um mapa dobrado no ponto de apoio. Há tempo para abrir a mochila.", 3),
    ))
    texto(chegada)
    carta = choice([c for c in CARTAS if c not in saida.cartas])
    escolhas = {
        "1": f"Fazer uma pausa · recupere até {ganho} de fôlego",
        "2": f"Reabastecer a mochila · ganhe {CARTAS[carta][0]}",
    }
    if _escolher(escolhas) == "1":
        saida.folego = min(FOLEGO_MAXIMO, saida.folego + ganho)
        texto(f"Você volta com {saida.folego} de fôlego.")
    else:
        saida.cartas.append(carta)
        texto(f"{CARTAS[carta][0]} agora está na mochila. {CARTAS[carta][1]}")
    avancar("Continuar a saída")


def _investigar(jogador, parada, titulo, caminho, saida):
    aviso = ""
    while True:
        tela(titulo, caminho)
        texto(parada.cena)
        secao(f"Fôlego {saida.folego}/{FOLEGO_MAXIMO} · Cartas na mochila {len(saida.cartas)}")
        if aviso:
            texto(aviso)
        escolhas = {}
        for n, acao in enumerate(parada.acoes, 1):
            custo = 0 if saida.bussola else acao.custo
            legenda = f"{custo} de fôlego" if custo else "sem custo"
            escolhas[str(n)] = f"{acao.rotulo} · {legenda}"
        if saida.cartas:
            escolhas["m"] = "Abrir mochila"
        escolha = _escolher(escolhas)
        if escolha == "m":
            aviso = _usar_carta(saida)
            continue
        indice = int(escolha) - 1
        acao = parada.acoes[indice]
        custo = 0 if saida.bussola else acao.custo
        if custo > saida.folego:
            aviso = "Faltou fôlego para essa observação. Tente a ação sem custo ou abra a mochila."
            continue
        break

    saida.folego -= custo
    if acao.custo:
        saida.bussola = False
    registros = [(indice, acao)]
    if saida.binoculo:
        outro = 1 - indice
        registros.append((outro, parada.acoes[outro]))
        saida.binoculo = False
    saida.detalhadas += int(any(acao.custo for _, acao in registros))
    secao("Seu caderno ganhou um registro" if len(registros) == 1 else "Duas observações no caderno")
    for indice, acao in registros:
        _anotar(jogador, parada.codigo, f"observacao-{indice + 1}", acao.descoberta)


def _percorrer(jogador, rota):
    encontros = {e["codigo"]: e["titulo"] for e in listar_encontros_campo(rota.bioma)}
    codigos = tuple(p if isinstance(p, str) else p.codigo for p in rota.paradas)
    if not all(codigo in encontros for codigo in codigos):
        tela("Trilha indisponível", rota.titulo)
        texto("Algumas paradas desta saída precisam ser carregadas no banco.")
        avancar("Voltar às rotas")
        return

    saida = _preparar(rota)
    base = None
    total = len(rota.paradas)
    for numero, (parada, codigo) in enumerate(zip(rota.paradas, codigos), 1):
        titulo = encontros[codigo]
        caminho = f"{rota.bioma} / {rota.titulo} · {numero} de {total}"
        if parada == "cerrado-camera":
            base = _primeira_observacao(jogador, codigo, titulo, caminho)
        elif parada == "cerrado-sementes":
            _sementes(jogador, codigo, titulo, caminho, base)
        elif parada == "cerrado-corredor":
            _corredor(jogador, codigo, titulo, caminho)
        else:
            _investigar(jogador, parada, titulo, caminho, saida)
        if numero == total:
            anotar_campo(jogador, codigo, "rota-concluida", f"Completei a expedição {rota.titulo}.")
        avancar("Próxima parada" if numero < total else "Regressar à base")
        if numero == 2:
            _intervalo(rota, saida)

    tela("De volta à base", rota.titulo)
    gravura(arte.NOITE, cor="32")
    texto(rota.retorno)
    secao(f"Relatório encerrado · {total} paradas")
    if saida.detalhadas:
        texto(f"Paradas com observação detalhada: {saida.detalhadas}. Seu diário guardou o que você encontrou.")
    else:
        texto("Seu diário está pronto para reler. Em outra saída, experimente uma observação diferente.")
    avancar("Voltar às rotas")


def _escolher_rota(jogador, bioma):
    rotas = [rota for rota in ROTAS if rota.bioma == bioma]
    while True:
        concluidas = listar_rotas_concluidas(jogador)
        tela(bioma, "Expedições / Rotas")
        escolhas = {}
        for i, rota in enumerate(rotas, 1):
            ultima = rota.paradas[-1]
            estado = " · concluída" if ultima.codigo in concluidas else ""
            escolhas[str(i)] = f"{rota.titulo} · {len(rota.paradas)} paradas{estado}"
        try:
            rota = rotas[int(_escolher(escolhas)) - 1]
        except VoltarDaTrilha:
            return
        try:
            _percorrer(jogador, rota)
        except VoltarDaTrilha:
            tela("De volta à base", rota.titulo)
            texto("A saída ficou aqui por hoje. Você pode ler as observações que fez no diário.")
            avancar("Voltar às rotas")


def abrir_expedicoes(jogador):
    biomas = list(dict.fromkeys(rota.bioma for rota in ROTAS))
    while True:
        tela("Expedições", f"Base de campo / {jogador['nome']}")
        gravura(arte.ACAMPAMENTO, cor="32")
        texto("Escolha onde passar a próxima manhã de campo. Seu diário viaja com você.")
        escolhas = {str(i): b for i, b in enumerate(biomas, 1)}
        escolhas["d"] = "Abrir meu diário de campo"
        try:
            escolha = _escolher(escolhas)
        except VoltarDaTrilha:
            return
        if escolha == "d":
            mostrar_diario(jogador["id"])
            avancar("Voltar à base")
        else:
            _escolher_rota(jogador["id"], escolhas[escolha])
