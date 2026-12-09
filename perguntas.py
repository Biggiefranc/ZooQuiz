
import random
from conexao import abrir_cursor


def buscar_perguntas():
    consulta = """
        SELECT
            p.id,
            p.enunciado,
            p.resposta,
            p.pontuacao,
            p.alternativa_a,
            p.alternativa_b,
            p.alternativa_c,
            p.alternativa_d,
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
    return {
        "A": pergunta["alternativa_a"],
        "B": pergunta["alternativa_b"],
        "C": pergunta["alternativa_c"],
        "D": pergunta["alternativa_d"],
        "correta": pergunta["resposta"].strip().upper()
    }