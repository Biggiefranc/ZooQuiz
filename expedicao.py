"""Roteiro jogável do Cerrado. As anotações são salvas no momento da descoberta."""

import arte
from database import anotar_campo, ler_diario_campo, listar_encontros_campo
from terminal import animar, avancar, gravura, opcoes, prompt, secao, tela, texto


class VoltarDaTrilha(Exception):
    """O jogador escolheu voltar em um dos encontros."""


def _escolher(escolhas):
    print()
    opcoes(escolhas)
    while True:
        escolha = input(prompt("Escolha · 0 para o menu")).strip()
        if escolha == "0":
            raise VoltarDaTrilha
        if escolha in escolhas:
            return escolha
        texto("Escolha um dos números disponíveis.")


def _anotar(jogador, encontro, chave, observacao):
    anotar_campo(jogador, encontro, chave, observacao)
    texto(observacao, prefixo="• ")


def _primeira_observacao(jogador, encontro, titulo):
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
        tela(titulo, "Cerrado / Encontro 1 de 3")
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

    tela("Registrar hipótese", "Cerrado / Primeira observação")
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


def _sementes(jogador, encontro, base, titulo):
    rever = False
    while True:
        tela(titulo, "Cerrado / Encontro 2 de 3")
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


def _corredor(jogador, encontro, titulo):
    escolha = ""
    observacao = ""
    while True:
        tela(titulo, "Cerrado / Encontro 3 de 3")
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
    tela("Diário de campo", "Expedição / Cerrado")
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


def expedicao_cerrado(jogador):
    recado = ""
    concluida = False
    try:
        while True:
            tela("Expedição no Cerrado", f"Base de campo / {jogador['nome']}")
            gravura(arte.NOITE if concluida else arte.ACAMPAMENTO, cor="32")
            texto(recado or "O rádio chia dentro da barraca. Há uma foto para buscar, sementes para seguir "
                  "e uma clareira para atravessar. Seu caderno vai na mochila.")
            acao = _escolher({"1": "Percorrer a trilha desde o início", "2": "Ler meu diário de campo"})
            if acao == "2":
                mostrar_diario(jogador["id"])
                avancar("Voltar à base")
                continue
            encontros = listar_encontros_campo("Cerrado")
            roteiro = ("cerrado-camera", "cerrado-sementes", "cerrado-corredor")
            if tuple(e["codigo"] for e in encontros) != roteiro:
                recado = ("A trilha precisa dos três encontros ativos no Cerrado. Confira o cadastro da expedição.")
                continue
            base = None
            for numero, encontro in enumerate(encontros, 1):
                codigo = encontro["codigo"]
                if codigo == "cerrado-camera":
                    base = _primeira_observacao(jogador["id"], codigo, encontro["titulo"])
                elif codigo == "cerrado-sementes":
                    _sementes(jogador["id"], codigo, base, encontro["titulo"])
                else:
                    _corredor(jogador["id"], codigo, encontro["titulo"])
                avancar("Próximo encontro" if numero < len(roteiro) else "Voltar à base")
            concluida = True
            recado = ("Expedição concluída! A luz da barraca acende. Você abre o caderno e encontra uma espécie "
                      "identificada, sementes em trânsito e uma passagem desenhada.")
    except VoltarDaTrilha:
        return
