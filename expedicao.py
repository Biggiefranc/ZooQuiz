"""Roteiro jogável do Cerrado. As anotações são salvas no momento da descoberta."""

from database import anotar_campo, ler_diario_campo, listar_encontros_campo


class VoltarDaTrilha(Exception):
    """O jogador escolheu voltar em um dos encontros."""


def _escolher(opcoes):
    for numero, texto in opcoes.items():
        print(f"{numero} - {texto}")
    while True:
        escolha = input("Sua escolha (0 para voltar): ").strip()
        if escolha == "0":
            raise VoltarDaTrilha
        if escolha in opcoes:
            return escolha
        print("Escolha um dos números disponíveis.")


def _anotar(jogador, encontro, chave, texto):
    anotar_campo(jogador, encontro, chave, texto)
    print(f"  [Diário] {texto}")


def _primeira_observacao(jogador, encontro):
    print("Uma câmera registrou um animal atravessando a trilha. A cabeça ficou fora do quadro.")
    opcoes = {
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
    while True:
        print(f"\nVocê pode consultar mais {2 - len(vistas)} evidência(s) antes do registro.")
        escolha = _escolher(opcoes)
        if escolha == "4":
            if "1" in vistas or "2" in vistas:
                break
            print("O guia pede uma observação feita na trilha. Examine a foto ou as anotações sobre os frutos.")
        elif escolha in vistas:
            print(f"Releitura: {pistas[escolha][1]}")
        elif len(vistas) == 2:
            print("A câmera precisa voltar à base. Releia uma pista ou registre sua hipótese.")
        else:
            chave, texto = pistas[escolha]
            _anotar(jogador, encontro, chave, texto)
            vistas.append(escolha)

    provas = {n: opcoes[n] for n in vistas if n != "3"}
    if len(provas) == 2:
        print("Qual observação você vai citar no registro?")
        base = _escolher(provas)
    else:
        base = next(iter(provas))
    print("Que espécie explica sua observação?")
    revisada = False
    while _escolher({"1": "Tamanduá-bandeira", "2": "Lobo-guará"}) != "2":
        revisada = True
        if base == "1":
            print("O guia volta à foto. A silhueta tem as pernas altas e finas de um canídeo. Reveja sua hipótese.")
        else:
            print("O guia destaca a mordida no fruto. A dieta de formigas e cupins do tamanduá "
                  "não explica bem esta cena. Reveja sua hipótese.")
    fundamento = "pela silhueta na foto" if base == "1" else "pela alimentação na trilha"
    if revisada:
        _anotar(jogador, encontro, "revisao-" + pistas[base][0],
                f"Revi a hipótese do tamanduá {fundamento} e reconheci o lobo-guará.")
    _anotar(jogador, encontro, "identificacao-" + pistas[base][0], f"Identifiquei o lobo-guará {fundamento}.")
    return base


def _sementes(jogador, encontro, base):
    if base == "1":
        print("A silhueta permitiu identificar o visitante. Agora a equipe quer saber o que ele leva consigo.")
    else:
        print("Você já viu o lobo comer a fruta-do-lobo. Agora acompanhe o destino das sementes.")
    print("Hipótese da equipe: o lobo-guará transporta sementes para longe da planta de origem.")
    fichas = {
        "1": "À sombra da lobeira, há um fruto aberto com sementes no chão.",
        "2": "Adiante na trilha, a câmera registra o lobo defecando. A amostra contém sementes de lobeira.",
    }
    print(f"\nFicha A — {fichas['1']}\nFicha B — {fichas['2']}")
    print("Qual ficha você enviaria como evidência de transporte?")
    while _escolher({"1": "Enviar a ficha A", "2": "Enviar a ficha B"}) == "1":
        print("O fruto também poderia ter caído da árvore. A ficha A não liga um animal ao deslocamento. "
              "Procure o registro que reúne o transportador e as sementes em outro ponto.")
    _anotar(jogador, encontro, "dispersao",
            "Liguei as sementes na amostra ao lobo observado longe da lobeira. Isso sustenta a dispersão.")


def _corredor(jogador, encontro):
    print("No mapa da reserva, duas manchas de mata usadas pela onça-pintada estão separadas "
          "por uma faixa desmatada. A equipe pode restaurar uma faixa de vegetação.")
    print("\n[Mata oeste]     . . . clareira . . .     [Mata leste]")
    print("Onde você colocaria a faixa para favorecer o deslocamento entre as matas?")
    while True:
        escolha = _escolher({
            "1": "Alargar a borda da mata oeste",
            "2": "Plantar uma faixa ao longo da borda da mata leste",
            "3": "Ligar as bordas das duas matas através da clareira",
        })
        if escolha == "3":
            print("[Mata oeste]========== corredor ==========[Mata leste]")
            _anotar(jogador, encontro, "corredor",
                    "Tracei um corredor de vegetação entre os fragmentos. O mapa agora oferece "
                    "uma rota contínua de cobertura para as onças.")
            return
        lado = "oeste" if escolha == "1" else "leste"
        print("Prévia:", "[Mata oeste]++++    . . .    [Mata leste]" if escolha == "1"
              else "[Mata oeste]    . . .    ++++[Mata leste]")
        _anotar(jogador, encontro, "borda-" + lado,
                f"No mapa, ampliar a borda {lado} aumentou a área de cobertura, mas deixou a clareira no caminho.")
        print("A equipe devolve o desenho antes do plantio. Você pode reposicionar a faixa.")


def mostrar_diario(id_usuario):
    print("\nDIÁRIO DE CAMPO")
    notas = ler_diario_campo(id_usuario)
    if not notas:
        print("Seu diário está em branco. A primeira pista que você examinar abre o registro.")
    for nota in notas:
        print(f"  • {nota['bioma']} · {nota['titulo']} — {nota['texto']}")


def expedicao_cerrado(jogador):
    print(f"\nEXPEDIÇÃO NO CERRADO · {jogador['nome']}")
    try:
        while True:
            acao = _escolher({"1": "Percorrer a trilha desde o início", "2": "Ler meu diário de campo"})
            if acao == "2":
                mostrar_diario(jogador["id"])
                continue
            encontros = listar_encontros_campo("Cerrado")
            roteiro = ("cerrado-camera", "cerrado-sementes", "cerrado-corredor")
            if tuple(e["codigo"] for e in encontros) != roteiro:
                print("A trilha precisa dos três encontros ativos no Cerrado. Confira o cadastro da expedição.")
                continue
            print("Missão: identificar o visitante da trilha, seguir as sementes e propor uma passagem para a fauna.")
            base = None
            for numero, encontro in enumerate(encontros, 1):
                codigo = encontro["codigo"]
                print(f"\nCERRADO · {numero}/3 · {encontro['titulo']}")
                if codigo == "cerrado-camera":
                    base = _primeira_observacao(jogador["id"], codigo)
                elif codigo == "cerrado-sementes":
                    _sementes(jogador["id"], codigo, base)
                else:
                    _corredor(jogador["id"], codigo)
            print("\nDe volta à base! Seu relatório reúne a identificação, a dispersão e a passagem entre as matas.")
            mostrar_diario(jogador["id"])
    except VoltarDaTrilha:
        print("De volta ao menu. As observações já registradas ficam no seu diário.")
