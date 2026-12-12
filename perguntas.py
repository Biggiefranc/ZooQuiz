from random import shuffle
from string import ascii_uppercase

from database import listar_perguntas_disponiveis


def buscar_perguntas():
    return listar_perguntas_disponiveis()


def gerar_alternativas(pergunta):
    opcoes = list(pergunta["alternativas"])
    shuffle(opcoes)
    return dict(zip(ascii_uppercase, opcoes))
