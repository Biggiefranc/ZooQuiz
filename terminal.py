"""Apresentação compartilhada pelos menus do ZooQuiz."""

import os
import shutil
import sys
import textwrap
import time


def _ansi():
    return (sys.stdout.isatty() and sys.stdin.isatty() and os.getenv("TERM") != "dumb"
            and (os.name != "nt" or "WT_SESSION" in os.environ or os.getenv("TERM")))


def estilo(texto, codigo):
    if _ansi() and "NO_COLOR" not in os.environ:
        return f"\033[{codigo}m{texto}\033[0m"
    return texto


def _largura():
    return max(12, min(74, shutil.get_terminal_size().columns - 2))


def texto(mensagem, *, prefixo="", destaque=False):
    """Alinha a continuação de uma alternativa ou nota com o começo de seu texto."""
    for linha in str(mensagem).split("\n"):
        bloco = textwrap.fill(linha, width=_largura(), initial_indent="  " + prefixo,
                              subsequent_indent="  " + " " * len(prefixo))
        print(estilo(bloco, "1") if destaque else bloco)


def tela(titulo, caminho="ZooQuiz"):
    if _ansi():
        print("\033[2J\033[H", end="")
    else:
        print("\n")
    texto(caminho)
    texto(titulo, destaque=True)
    print(estilo("  " + "─" * (_largura() - 2), "36"))
    print()


def _versao_que_cabe(versoes, janela, reservar_linhas):
    for indice, versao in enumerate(versoes):
        linhas = versao.strip("\n").splitlines()
        if max(map(len, linhas)) + 2 > janela.columns:
            continue
        if len(linhas) == 1 or len(linhas) + reservar_linhas <= janela.lines:
            return indice
    return None


def _imprimir_arte(desenho, cor, prefixo=""):
    linhas = desenho.strip("\n").splitlines()
    bloco = "\n".join("  " + (estilo(l.rstrip(), cor) if cor else l.rstrip()) for l in linhas)
    print(prefixo + bloco, flush=True)
    return len(linhas)


def gravura(versoes, *, cor="33", reservar_linhas=14):
    indice = _versao_que_cabe(versoes, shutil.get_terminal_size(), reservar_linhas)
    if indice is not None:
        _imprimir_arte(versoes[indice], cor)
        print()


def animar(versoes, quadro, ultimo, *, intervalo=0.10, cor="33", reservar_linhas=14, movimento=True):
    """Escolhe o formato pela arte final e repinta só as linhas da ilustração."""
    janela = shutil.get_terminal_size()
    indice = _versao_que_cabe(versoes, janela, reservar_linhas)
    if indice is None:
        return
    if not (movimento and _ansi() and os.getenv("ZOOQUIZ_ANIMACOES") != "0"):
        _imprimir_arte(quadro(indice, ultimo), cor)
        print()
        return

    altura = 0
    anterior = None
    try:
        print("\033[?25l", end="")
        for passo in range(ultimo + 1):
            reposicionar = f"\033[{altura}F\033[J" if altura else ""
            if shutil.get_terminal_size() != janela:
                indice = _versao_que_cabe(versoes, shutil.get_terminal_size(), reservar_linhas)
                if indice is None:
                    print(reposicionar, end="")
                else:
                    _imprimir_arte(quadro(indice, ultimo), cor, reposicionar)
                break
            desenho = quadro(indice, passo)
            if desenho != anterior:
                altura = _imprimir_arte(desenho, cor, reposicionar)
                anterior = desenho
            if passo < ultimo:
                time.sleep(intervalo)
    finally:
        print("\033[?25h", end="", flush=True)
    print()


def secao(titulo):
    print()
    texto(titulo, destaque=True)


def opcoes(itens):
    for tecla, nome in itens.items():
        texto(nome, prefixo=f"[{tecla}]  ")


def grupos_menu(grupos):
    """Mostra os grupos lado a lado quando os rótulos cabem por inteiro."""
    colunas = [[titulo, *(f"[{k}]  {v}" for k, v in itens.items())] for titulo, itens in grupos]
    larguras = [max(map(len, coluna)) for coluna in colunas]
    if sum(larguras) + 4 * (len(colunas) - 1) + 2 <= _largura():
        for linha in range(max(map(len, colunas))):
            partes = [(coluna[linha] if linha < len(coluna) else "").ljust(largura)
                      for coluna, largura in zip(colunas, larguras)]
            texto("    ".join(partes).rstrip(), destaque=linha == 0)
    else:
        for numero, (titulo, itens) in enumerate(grupos):
            if numero:
                print()
            texto(titulo, destaque=True)
            opcoes(itens)


def prompt(rotulo):
    return "\n  " + estilo(rotulo, "36") + " › "


def avancar(destino):
    # A leitura pelo terminal fica no ritmo do jogador. Um roteiro por pipe continua sequencial.
    if sys.stdin.isatty() and sys.stdout.isatty():
        input(prompt(f"Enter · {destino}"))
