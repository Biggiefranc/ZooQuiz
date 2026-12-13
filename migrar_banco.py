"""Migra um ZooQuiz antigo em uma cópia antes de trocar as tabelas em uso."""

import argparse
import re
from datetime import datetime
from pathlib import Path

from conexao import conectar

PROJETO = Path(__file__).resolve().parent
TABELAS_ANTIGAS = {
    "Bioma": "id, nome, descricao",
    "Animal": "id, nome, nome_cientifico, descricao, id_bioma",
    "Usuarios": "id, nome",
    "Perguntas": (
        "id, enunciado, resposta, pontuacao, id_animal, "
        "alternativa_a, alternativa_b, alternativa_c, alternativa_d, dificuldade"
    ),
    "Respostas_Usuarios": "id, id_usuario, id_perguntas, pontuacao_total",
}
TABELAS_NOVAS = ("bioma", "animal", "animal_bioma", "usuario", "pergunta", "alternativa", "tentativa")


TABELAS_DE_CAMPO = ("encontro_campo", "nota_campo")


def criar_tabelas_de_campo(cursor, existentes):
    """Usa as definições do schema também nas instalações que já têm jogadores."""
    schema = (PROJETO / "schema.sql").read_text(encoding="utf-8")
    for nome in TABELAS_DE_CAMPO:
        if nome not in existentes:
            ddl = re.search(rf"^CREATE TABLE {nome} \(.*?;", schema, re.MULTILINE | re.DOTALL)
            if ddl is None:
                raise RuntimeError(f"Definição de {nome} ausente em schema.sql.")
            cursor.execute(ddl.group())


def identificador(nome):
    return chr(96) + nome.replace(chr(96), chr(96) * 2) + chr(96)


def tabela(banco, nome):
    return f"{identificador(banco)}.{identificador(nome)}"


def ler_legado(cursor, banco):
    dados = {}
    for nome, colunas in TABELAS_ANTIGAS.items():
        cursor.execute(f"SELECT {colunas} FROM {tabela(banco, nome)} ORDER BY id")
        dados[nome] = cursor.fetchall()
    return dados


def executar_arquivo(cursor, nome):
    cursor.execute((PROJETO / nome).read_text(encoding="utf-8"))
    while cursor.nextset():
        if cursor.with_rows:
            cursor.fetchall()


def consolidar_biomas(biomas):
    """Reúne registros com o mesmo nome e guarda o ID que substitui cada duplicata."""
    por_nome = {}
    ids = {}
    for codigo, nome, descricao in biomas:
        principal, descricoes = por_nome.setdefault(nome, (codigo, []))
        ids[codigo] = principal
        if descricao and descricao not in descricoes:
            descricoes.append(descricao)
    linhas = [(codigo, nome, "\n\n".join(descricoes) or None)
              for nome, (codigo, descricoes) in por_nome.items()]
    return linhas, ids


def copiar_legado(cursor, dados, biomas):
    cursor.executemany("INSERT INTO bioma (id, nome, descricao) VALUES (%s, %s, %s)", biomas)
    cursor.executemany(
        "INSERT INTO animal (id, nome, nome_cientifico, descricao) VALUES (%s, %s, NULLIF(%s, ''), %s)",
        [animal[:4] for animal in dados["Animal"]],
    )
    cursor.executemany("INSERT INTO usuario (id, nome, criado_em) VALUES (%s, %s, NULL)", dados["Usuarios"])
    cursor.executemany(
        "INSERT INTO pergunta (id, enunciado, pontuacao, id_animal, dificuldade) VALUES (%s, %s, %s, %s, %s)",
        [(p[0], p[1], p[3], p[4], p[9]) for p in dados["Perguntas"]],
    )
    cursor.executemany(
        "INSERT INTO alternativa (id_pergunta, id, texto) VALUES (%s, %s, %s)",
        [(p[0], numero, texto) for p in dados["Perguntas"] for numero, texto in enumerate(p[5:9], 1)],
    )
    cursor.executemany(
        "UPDATE pergunta SET id_alternativa_correta = %s WHERE id = %s",
        [("ABCD".index(p[2]) + 1, p[0]) for p in dados["Perguntas"]],
    )
    cursor.executemany(
        "INSERT INTO tentativa (id_usuario, id_pergunta, pontos_ganhos, respondido_em) VALUES (%s, %s, %s, NULL)",
        [r[1:] for r in dados["Respostas_Usuarios"]],
    )


def restaurar_vinculos(cursor, animais, mapa_biomas, corrigir):
    cursor.execute("SELECT id_animal, id_bioma FROM animal_bioma")
    vinculos = set(cursor.fetchall())
    animais_da_carga = {animal for animal, _ in vinculos}
    originais = {(animal[0], mapa_biomas[animal[4]]) for animal in animais}
    pendentes = {
        vinculo for vinculo in originais - vinculos
        if not corrigir or vinculo[0] not in animais_da_carga
    }
    cursor.executemany(
        "INSERT INTO animal_bioma (id_animal, id_bioma) VALUES (%s, %s)", sorted(pendentes)
    )
    corrigidos = originais - vinculos - pendentes
    return vinculos | pendentes, corrigidos


def conferir_historico(cursor, dados, vinculos):
    cursor.execute("SELECT id_usuario, id_pergunta, pontos_ganhos FROM tentativa ORDER BY id_usuario, id_pergunta")
    if cursor.fetchall() != sorted(r[1:] for r in dados["Respostas_Usuarios"]):
        raise RuntimeError("As tentativas copiadas divergem do histórico original.")
    cursor.execute("SELECT id, nome FROM usuario ORDER BY id")
    if cursor.fetchall() != dados["Usuarios"]:
        raise RuntimeError("Os usuários da cópia divergem dos usuários originais.")
    cursor.execute(
        "SELECT id, enunciado, id_alternativa_correta, pontuacao, id_animal, dificuldade FROM pergunta"
    )
    copiados = {linha[0]: linha for linha in cursor.fetchall()}
    cursor.execute("SELECT id_pergunta, id, texto FROM alternativa")
    opcoes = {(pergunta, numero): texto for pergunta, numero, texto in cursor.fetchall()}
    for p in dados["Perguntas"]:
        esperado = (p[0], p[1], "ABCD".index(p[2]) + 1, p[3], p[4], p[9])
        alternativas = tuple(opcoes.get((p[0], numero)) for numero in range(1, 5))
        if copiados.get(p[0]) != esperado or alternativas != p[5:9]:
            raise RuntimeError(f"A pergunta {p[0]} diverge do cadastro original.")
    cursor.execute("SELECT id_animal, id_bioma FROM animal_bioma")
    if set(cursor.fetchall()) != vinculos:
        raise RuntimeError("Os vínculos entre animais e biomas divergem da cópia esperada.")


def trocar_tabelas(cursor, banco, copia, anterior, dados):
    antigas = [(tabela(banco, nome), tabela(anterior, nome)) for nome in TABELAS_ANTIGAS]
    novas = [(tabela(copia, nome), tabela(banco, nome)) for nome in TABELAS_NOVAS + TABELAS_DE_CAMPO]
    trocas = antigas + novas
    locks = ", ".join(f"{origem} WRITE" for origem, _ in trocas)
    cursor.execute(f"LOCK TABLES {locks}")
    try:
        if ler_legado(cursor, banco) != dados:
            raise RuntimeError("O banco antigo mudou durante a preparação. Pare o jogo e execute novamente.")
        renomeacoes = ", ".join(f"{origem} TO {destino}" for origem, destino in trocas)
        cursor.execute("RENAME TABLE " + renomeacoes)
    finally:
        cursor.execute("UNLOCK TABLES")


def migrar(aplicar, corrigir):
    with conectar() as conexao, conexao.cursor(buffered=True) as cursor:
        banco = conexao.database
        sufixo = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        copia = f"{banco[:27]}_novo_{sufixo}"
        anterior = f"{banco[:27]}_legado_{sufixo}"
        cursor.execute("SET SESSION lock_wait_timeout = 15")
        cursor.execute("SHOW TABLES")
        tabelas = {linha[0] for linha in cursor.fetchall()}
        if tabelas - set(TABELAS_DE_CAMPO) == set(TABELAS_NOVAS):
            cursor.execute("SHOW COLUMNS FROM pergunta LIKE 'explicacao'")
            falta_coluna = cursor.fetchone() is None
            if aplicar:
                if falta_coluna:
                    cursor.execute("ALTER TABLE pergunta ADD COLUMN explicacao TEXT AFTER enunciado")
                criar_tabelas_de_campo(cursor, tabelas)
                for carga in ("primeiroCadastro.sql", "cadastrosBanco.sql"):
                    executar_arquivo(cursor, carga)
                print(f"Conteúdo atualizado em {banco}.")
            elif falta_coluna or not set(TABELAS_DE_CAMPO) <= tabelas:
                print("Use --aplicar para completar a estrutura e carregar o conteúdo do jogo.")
            else:
                print(f"{banco} já tem a coluna de explicação. Use --aplicar para sincronizar as cargas.")
            return
        if tabelas != set(TABELAS_ANTIGAS):
            raise RuntimeError(f"As tabelas de {banco} não correspondem ao schema legado esperado.")

        conexao.commit()
        conexao.start_transaction(consistent_snapshot=True, isolation_level="REPEATABLE READ")
        dados = ler_legado(cursor, banco)
        conexao.commit()
        pendentes = [p[0] for p in dados["Perguntas"] if p[2] not in ("A", "B", "C", "D")]
        if pendentes:
            raise RuntimeError(f"Revise o gabarito das perguntas legadas: {pendentes}.")
        biomas, mapa_biomas = consolidar_biomas(dados["Bioma"])

        cursor.execute(f"CREATE DATABASE {identificador(copia)} CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci")
        print(f"Cópia de trabalho: {copia}", flush=True)
        conexao.database = copia
        executar_arquivo(cursor, "schema.sql")
        copiar_legado(cursor, dados, biomas)
        conexao.commit()
        executar_arquivo(cursor, "primeiroCadastro.sql")
        executar_arquivo(cursor, "cadastrosBanco.sql")
        vinculos, corrigidos = restaurar_vinculos(cursor, dados["Animal"], mapa_biomas, corrigir)
        conferir_historico(cursor, dados, vinculos)
        conexao.commit()
        print(f"Conferidos {len(dados['Usuarios'])} usuários e {len(dados['Respostas_Usuarios'])} tentativas.")
        print(f"Biomas unificados: {len(mapa_biomas) - len(biomas)}. Vínculos legados corrigidos: {len(corrigidos)}.")

        if aplicar:
            cursor.execute(f"CREATE DATABASE {identificador(anterior)} CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci")
            trocar_tabelas(cursor, banco, copia, anterior, dados)
            conexao.database = banco
            conferir_historico(cursor, dados, vinculos)
            print(f"Migração aplicada a {banco}. Tabelas antigas preservadas em {anterior}.")
        else:
            print(f"Cópia validada em {copia}. Use --aplicar para migrar {banco}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--aplicar", action="store_true", help="Troca as tabelas após validar a cópia.")
    parser.add_argument(
        "--corrigir-vinculos-carga", action="store_true",
        help="Para espécies da carga oficial, aplica os biomas da carga no lugar do vínculo legado.",
    )
    args = parser.parse_args()
    migrar(args.aplicar, args.corrigir_vinculos_carga)
