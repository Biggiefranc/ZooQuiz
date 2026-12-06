
import random
from conexao import abrir_cursor


def buscar_perguntas():
    consulta = """
        SELECT
            p.id,
            p.enunciado,
            p.resposta,
            p.pontuacao,
            a.nome AS animal,
            a.descricao AS descricao_animal,
            b.nome AS bioma,
            b.descricao AS descricao_bioma
        FROM Perguntas p
        INNER JOIN Animal a ON p.id_animal = a.id
        INNER JOIN Bioma b ON a.id_bioma = b.id
        ORDER BY RAND()
        LIMIT 10
    """

    with abrir_cursor() as cursor:
        cursor.execute(consulta)
        return cursor.fetchall()


def gerar_alternativas(pergunta):
    correta = pergunta["resposta"]

    consulta = """
        SELECT DISTINCT resposta
        FROM Perguntas
        WHERE id != %s
    """

    with abrir_cursor() as cursor:
        cursor.execute(consulta, (pergunta["id"],))
        respostas = cursor.fetchall()

    incorretas = [
        item["resposta"]
        for item in respostas
        if item["resposta"].strip().casefold()
        != correta.strip().casefold()
    ]

    incorretas = list(set(incorretas))

    if len(incorretas) < 3:
        raise ValueError(
            "Não existem três respostas incorretas disponíveis."
        )

    alternativas = random.sample(incorretas, 3)
    alternativas.append(correta)

    random.shuffle(alternativas)

    letras = ["A", "B", "C", "D"]

    resultado = dict(zip(letras, alternativas))

    resultado["correta"] = next(
        letra
        for letra, resposta in resultado.items()
        if resposta == correta
    )

    return resultado
