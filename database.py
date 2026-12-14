from collections import Counter
from random import shuffle
from string import ascii_letters

from mysql.connector import IntegrityError

from conexao import CONFLITOS_DE_INTEGRIDADE, abrir_cursor
from conexao import consultar as _listar
from conexao import gravar as _gravar

MAX_INT = 2_147_483_647
DIFICULDADES = ("Facil", "Medio", "Dificil")


def _id_valido(valor):
    return type(valor) is int and 0 < valor <= MAX_INT


def _texto_valido(valor, limite):
    return isinstance(valor, str) and 0 < len(valor.strip()) <= limite


def _pergunta_valida(enunciado, resposta, pontuacao):
    return (
        isinstance(enunciado, str)
        and 0 < len(enunciado.strip().encode("utf-8")) <= 65_535
        and isinstance(resposta, str)
        and len(resposta.strip()) == 1
        and resposta.strip() in ascii_letters
        and type(pontuacao) is int
        and 0 <= pontuacao <= MAX_INT
    )


def _alternativas_limpas(alternativas):
    if not isinstance(alternativas, (tuple, list)) or not 2 <= len(alternativas) <= 26:
        return None
    if not all(_texto_valido(opcao, 255) for opcao in alternativas):
        return None
    opcoes = tuple(opcao.strip() for opcao in alternativas)
    return opcoes if len({opcao.casefold() for opcao in opcoes}) == len(opcoes) else None


# CRUD de biomas. O arquivamento conserva perguntas e tentativas existentes.
def criar_bioma(nome: str, descricao: str | None = None) -> bool:
    return _texto_valido(nome, 100) and _gravar(
        "INSERT INTO bioma (nome, descricao) VALUES (%s, %s)", (nome.strip(), descricao)
    )


def listar_biomas() -> list[dict]:
    return _listar("SELECT * FROM bioma WHERE arquivado_em IS NULL ORDER BY nome, id")


def atualizar_bioma(bioma_id: int, nome: str, descricao: str | None = None) -> bool:
    return _id_valido(bioma_id) and _texto_valido(nome, 100) and _gravar(
        "UPDATE bioma SET nome = %s, descricao = %s WHERE id = %s",
        (nome.strip(), descricao, bioma_id),
    )


def arquivar_bioma(bioma_id: int) -> bool:
    return _id_valido(bioma_id) and _gravar(
        "UPDATE bioma SET arquivado_em = CURRENT_TIMESTAMP WHERE id = %s AND arquivado_em IS NULL",
        (bioma_id,),
    )


def deletar_bioma(bioma_id: int) -> bool:
    return arquivar_bioma(bioma_id)


# CRUD de animais. Os vínculos com biomas são independentes do cadastro da espécie.
def criar_animal(
    nome: str, id_bioma: int, nome_cientifico: str | None = None, descricao: str | None = None,
) -> bool:
    if not _id_valido(id_bioma) or not _texto_valido(nome, 100):
        return False
    try:
        with abrir_cursor(escrita=True) as cursor:
            cursor.execute(
                "INSERT INTO animal (nome, nome_cientifico, descricao) VALUES (%s, %s, %s)",
                (nome.strip(), nome_cientifico, descricao),
            )
            cursor.execute(
                "INSERT INTO animal_bioma (id_animal, id_bioma) VALUES (%s, %s)",
                (cursor.lastrowid, id_bioma),
            )
    except IntegrityError as erro:
        if erro.errno in CONFLITOS_DE_INTEGRIDADE:
            return False
        raise
    return True


def vincular_animal_bioma(animal_id: int, bioma_id: int) -> bool:
    return _id_valido(animal_id) and _id_valido(bioma_id) and _gravar(
        "INSERT INTO animal_bioma (id_animal, id_bioma) VALUES (%s, %s)", (animal_id, bioma_id)
    )


def desvincular_animal_bioma(animal_id: int, bioma_id: int) -> bool:
    return _id_valido(animal_id) and _id_valido(bioma_id) and _gravar(
        "DELETE FROM animal_bioma WHERE id_animal = %s AND id_bioma = %s", (animal_id, bioma_id)
    )


def listar_animais(id_bioma: int | None = None) -> list[dict]:
    if id_bioma is not None and not _id_valido(id_bioma):
        return []
    sql = """
        SELECT a.*, GROUP_CONCAT(b.nome ORDER BY b.nome SEPARATOR ', ') AS nome_bioma
        FROM animal a
        JOIN animal_bioma ab ON ab.id_animal = a.id
        JOIN bioma b ON b.id = ab.id_bioma
        WHERE a.arquivado_em IS NULL AND b.arquivado_em IS NULL
    """
    params = ()
    if id_bioma is not None:
        sql += """ AND EXISTS (
            SELECT 1 FROM animal_bioma filtro JOIN bioma escolhido ON escolhido.id = filtro.id_bioma
            WHERE filtro.id_animal = a.id AND filtro.id_bioma = %s AND escolhido.arquivado_em IS NULL
        )"""
        params = (id_bioma,)
    return _listar(sql + " GROUP BY a.id ORDER BY a.nome, a.id", params)


def atualizar_animal(
    animal_id: int, nome: str, id_bioma: int,
    nome_cientifico: str | None = None, descricao: str | None = None,
) -> bool:
    if not (_id_valido(animal_id) and _id_valido(id_bioma) and _texto_valido(nome, 100)):
        return False
    try:
        with abrir_cursor(escrita=True) as cursor:
            cursor.execute(
                "UPDATE animal SET nome = %s, nome_cientifico = %s, descricao = %s WHERE id = %s",
                (nome.strip(), nome_cientifico, descricao, animal_id),
            )
            if not cursor.rowcount:
                return False
            # Acrescenta o bioma informado. Os demais vínculos podem ser removidos explicitamente.
            cursor.execute(
                "INSERT INTO animal_bioma (id_animal, id_bioma) VALUES (%s, %s) "
                "ON DUPLICATE KEY UPDATE id_animal = animal_bioma.id_animal",
                (animal_id, id_bioma),
            )
    except IntegrityError as erro:
        if erro.errno in CONFLITOS_DE_INTEGRIDADE:
            return False
        raise
    return True


def arquivar_animal(animal_id: int) -> bool:
    return _id_valido(animal_id) and _gravar(
        "UPDATE animal SET arquivado_em = CURRENT_TIMESTAMP WHERE id = %s AND arquivado_em IS NULL",
        (animal_id,),
    )


def deletar_animal(animal_id: int) -> bool:
    return arquivar_animal(animal_id)


# CRUD de perguntas e opções. Os IDs das opções são locais à pergunta.
def _inserir_alternativas(cursor, pergunta_id, opcoes):
    cursor.executemany(
        "INSERT INTO alternativa (id_pergunta, id, texto) VALUES (%s, %s, %s)",
        [(pergunta_id, numero, texto) for numero, texto in enumerate(opcoes, 1)],
    )


def criar_pergunta(
    enunciado: str, resposta: str, id_animal: int, pontuacao: int = 10,
    *, alternativas: tuple[str, ...] | None = None, dificuldade: str = "Facil", explicacao: str | None = None,
) -> bool:
    opcoes = _alternativas_limpas(alternativas)
    if opcoes is None or dificuldade not in DIFICULDADES:
        return False
    if not _id_valido(id_animal) or not _pergunta_valida(enunciado, resposta, pontuacao):
        return False
    correta = ord(resposta.strip().upper()) - ord("A") + 1
    if correta > len(opcoes):
        return False
    try:
        with abrir_cursor(escrita=True) as cursor:
            cursor.execute(
                "INSERT INTO pergunta (enunciado, pontuacao, id_animal, dificuldade, explicacao) VALUES (%s, %s, %s, %s, %s)",
                (enunciado.strip(), pontuacao, id_animal, dificuldade, explicacao),
            )
            pergunta_id = cursor.lastrowid
            _inserir_alternativas(cursor, pergunta_id, opcoes)
            cursor.execute(
                "UPDATE pergunta SET id_alternativa_correta = %s WHERE id = %s", (correta, pergunta_id)
            )
    except IntegrityError as erro:
        if erro.errno in CONFLITOS_DE_INTEGRIDADE:
            return False
        raise
    return True


_PERGUNTAS_PUBLICADAS = """
    SELECT p.*, a.nome AS animal, GROUP_CONCAT(b.nome ORDER BY b.nome SEPARATOR ', ') AS bioma
    FROM pergunta p
    JOIN animal a ON a.id = p.id_animal
    JOIN animal_bioma ab ON ab.id_animal = a.id
    JOIN bioma b ON b.id = ab.id_bioma
    WHERE p.arquivado_em IS NULL AND a.arquivado_em IS NULL AND b.arquivado_em IS NULL
      AND p.id_alternativa_correta IS NOT NULL
      AND EXISTS (SELECT 1 FROM alternativa op WHERE op.id_pergunta = p.id LIMIT 1 OFFSET 1)
"""


def _consultar_perguntas(sql, params, limite_rodada=None):
    with abrir_cursor() as cursor:
        cursor.execute(sql, params)
        perguntas = cursor.fetchall()
        if limite_rodada is not None:
            perguntas = _montar_rodada(perguntas, limite_rodada)
        if not perguntas:
            return []
        por_id = {pergunta["id"]: pergunta for pergunta in perguntas}
        for pergunta in perguntas:
            pergunta["alternativas"] = []
        marcadores = ", ".join(["%s"] * len(por_id))
        cursor.execute(
            f"SELECT id_pergunta, id, texto FROM alternativa WHERE id_pergunta IN ({marcadores}) ORDER BY id",
            tuple(por_id),
        )
        for opcao in cursor.fetchall():
            por_id[opcao["id_pergunta"]]["alternativas"].append(opcao)
        return perguntas


def listar_perguntas_por_bioma(id_bioma: int | None = None) -> list[dict]:
    sql = _PERGUNTAS_PUBLICADAS
    params = ()
    if id_bioma is not None:
        if not _id_valido(id_bioma):
            return []
        sql += " AND b.id = %s"
        params = (id_bioma,)
    return _consultar_perguntas(sql + " GROUP BY p.id, a.id ORDER BY p.id", params)


# A primeira tentativa vale para todas as edições da mesma pergunta da carga.
_SEM_TENTATIVA = """
    NOT EXISTS (
        SELECT 1 FROM tentativa t JOIN pergunta vista ON vista.id = t.id_pergunta
        WHERE t.id_usuario = %s AND (
            vista.id = p.id OR
            SUBSTRING_INDEX(vista.codigo_carga, '@', 1) = SUBSTRING_INDEX(p.codigo_carga, '@', 1)
        )
    )
"""


def listar_perguntas_disponiveis(id_usuario: int | None = None, limite: int = 10) -> list[dict]:
    if not _id_valido(limite):
        return []
    sql = _PERGUNTAS_PUBLICADAS
    params = ()
    if id_usuario is not None:
        if not _id_valido(id_usuario):
            return []
        sql += " AND " + _SEM_TENTATIVA
        params = (id_usuario,)
    return _consultar_perguntas(sql + " GROUP BY p.id, a.id", params, limite)


def _montar_rodada(candidatas, limite):
    shuffle(candidatas)
    total = min(limite, len(candidatas))
    rodada = []
    por_especie = Counter()
    for posicao in range(total):
        # Começa no fácil, passa pelo médio e termina no difícil, conforme o acervo disponível.
        nivel = round(2 * posicao / max(1, total - 1))

        def prioridade(pergunta):
            distancia = abs(DIFICULDADES.index(pergunta["dificuldade"]) - nivel)
            return distancia, por_especie[pergunta["id_animal"]]

        escolhida = min(candidatas, key=prioridade)
        rodada.append(escolhida)
        por_especie[escolhida["id_animal"]] += 1
        candidatas.remove(escolhida)
    return rodada


def listar_erros_usuario(id_usuario: int) -> list[dict]:
    # Escolhas desconhecidas do banco legado não permitem identificar um erro com certeza.
    sql = _PERGUNTAS_PUBLICADAS + """
        AND EXISTS (
            SELECT 1 FROM tentativa t JOIN pergunta vista ON vista.id = t.id_pergunta
            WHERE t.id_usuario = %s AND t.id_alternativa_escolhida <> vista.id_alternativa_correta
              AND (vista.id = p.id OR
                   SUBSTRING_INDEX(vista.codigo_carga, '@', 1) = SUBSTRING_INDEX(p.codigo_carga, '@', 1))
        )
        GROUP BY p.id, a.id ORDER BY a.nome, p.id
    """
    return _consultar_perguntas(sql, (id_usuario,))


def listar_descobertas(id_usuario: int, id_animal: int) -> list[dict]:
    return _listar("""
        SELECT DISTINCT vista.enunciado, COALESCE(vista.explicacao, atual.explicacao, g.texto) AS descoberta
        FROM tentativa t JOIN pergunta vista ON vista.id = t.id_pergunta
        JOIN alternativa g ON g.id_pergunta = vista.id AND g.id = vista.id_alternativa_correta
        LEFT JOIN pergunta atual ON atual.codigo_carga = CONCAT(vista.codigo_carga, '@2')
        WHERE t.id_usuario = %s AND vista.id_animal = %s
        ORDER BY vista.enunciado
    """, (id_usuario, id_animal))


def atualizar_pergunta(
    pergunta_id: int, enunciado: str, resposta: str, pontuacao: int, id_animal: int,
    *, alternativas: tuple[str, ...] | None = None, dificuldade: str | None = None, explicacao: str | None = None,
) -> bool:
    if not (_id_valido(pergunta_id) and _id_valido(id_animal)):
        return False
    if not _pergunta_valida(enunciado, resposta, pontuacao):
        return False
    opcoes = _alternativas_limpas(alternativas) if alternativas is not None else None
    if (alternativas is not None and opcoes is None) or (dificuldade is not None and dificuldade not in DIFICULDADES):
        return False
    correta = ord(resposta.strip().upper()) - ord("A") + 1
    try:
        with abrir_cursor(escrita=True) as cursor:
            cursor.execute("SELECT * FROM pergunta WHERE id = %s FOR UPDATE", (pergunta_id,))
            atual = cursor.fetchone()
            if atual is None:
                return False
            cursor.execute("SELECT id, texto FROM alternativa WHERE id_pergunta = %s ORDER BY id", (pergunta_id,))
            atuais = {opcao["id"]: opcao["texto"] for opcao in cursor.fetchall()}
            novas = dict(enumerate(opcoes, 1)) if opcoes is not None else atuais
            if correta not in novas:
                return False
            if (novas, correta, enunciado.strip(), id_animal) != (
                atuais, atual["id_alternativa_correta"], atual["enunciado"], atual["id_animal"],
            ):
                cursor.execute("SELECT 1 FROM tentativa WHERE id_pergunta = %s LIMIT 1", (pergunta_id,))
                if cursor.fetchone() is not None:
                    return False
            if novas != atuais:
                cursor.execute("UPDATE pergunta SET id_alternativa_correta = NULL WHERE id = %s", (pergunta_id,))
                cursor.execute("DELETE FROM alternativa WHERE id_pergunta = %s", (pergunta_id,))
                _inserir_alternativas(cursor, pergunta_id, opcoes)
            cursor.execute(
                """UPDATE pergunta SET enunciado = %s, id_alternativa_correta = %s,
                    pontuacao = %s, id_animal = %s, dificuldade = COALESCE(%s, dificuldade),
                    explicacao = COALESCE(%s, explicacao)
                    WHERE id = %s""",
                (enunciado.strip(), correta, pontuacao, id_animal, dificuldade, explicacao, pergunta_id),
            )
    except IntegrityError as erro:
        if erro.errno in CONFLITOS_DE_INTEGRIDADE:
            return False
        raise
    return True


def arquivar_pergunta(pergunta_id: int) -> bool:
    return _id_valido(pergunta_id) and _gravar(
        "UPDATE pergunta SET arquivado_em = CURRENT_TIMESTAMP WHERE id = %s AND arquivado_em IS NULL",
        (pergunta_id,),
    )


def deletar_pergunta(pergunta_id: int) -> bool:
    return arquivar_pergunta(pergunta_id)


# CRUD de usuários.
def cadastrar_ou_buscar_usuario(nome: str) -> dict | None:
    if not _texto_valido(nome, 100):
        return None
    with abrir_cursor(escrita=True) as cursor:
        params = (nome.strip(),)
        cursor.execute("INSERT INTO usuario (nome) VALUES (%s) ON DUPLICATE KEY UPDATE id = id", params)
        cursor.execute("SELECT id, nome FROM usuario WHERE nome = %s", params)
        return cursor.fetchone()


def buscar_usuario(nome: str) -> dict | None:
    registros = _listar("SELECT id, nome FROM usuario WHERE nome = %s", (nome.strip(),))
    return registros[0] if registros else None


def listar_usuarios() -> list[dict]:
    return _listar("SELECT * FROM usuario ORDER BY nome, id")


def atualizar_usuario(usuario_id: int, novo_nome: str) -> bool:
    return _id_valido(usuario_id) and _texto_valido(novo_nome, 100) and _gravar(
        "UPDATE usuario SET nome = %s WHERE id = %s", (novo_nome.strip(), usuario_id)
    )


def deletar_usuario(usuario_id: int) -> bool:
    return _id_valido(usuario_id) and _gravar("DELETE FROM usuario WHERE id = %s", (usuario_id,))


# A tentativa devolve os pontos da escrita confirmada para que o resumo use o mesmo valor.
def registrar_resposta_usuario(id_usuario: int, id_pergunta: int, id_alternativa: int) -> dict | None:
    if not all(_id_valido(valor) for valor in (id_usuario, id_pergunta, id_alternativa)):
        return None
    try:
        with abrir_cursor(escrita=True) as cursor:
            cursor.execute(
                """
                SELECT p.pontuacao, p.id_alternativa_correta, g.texto AS texto_correto
                FROM pergunta p JOIN alternativa op ON op.id_pergunta = p.id
                JOIN alternativa g ON g.id_pergunta = p.id AND g.id = p.id_alternativa_correta
                WHERE p.id = %s AND op.id = %s AND p.arquivado_em IS NULL
                  AND p.id_alternativa_correta IS NOT NULL AND
                """ + _SEM_TENTATIVA + " FOR UPDATE",
                (id_pergunta, id_alternativa, id_usuario),
            )
            pergunta = cursor.fetchone()
            if pergunta is None:
                return None
            acertou = id_alternativa == pergunta["id_alternativa_correta"]
            pontos = pergunta["pontuacao"] if acertou else 0
            cursor.execute(
                """
                INSERT INTO tentativa (id_usuario, id_pergunta, id_alternativa_escolhida, pontos_ganhos)
                VALUES (%s, %s, %s, %s)
                """,
                (id_usuario, id_pergunta, id_alternativa, pontos),
            )
            return {
                "acertou": acertou, "pontos": pontos, "id_correta": pergunta["id_alternativa_correta"],
                "texto_correto": pergunta["texto_correto"],
            }
    except IntegrityError as erro:
        if erro.errno in CONFLITOS_DE_INTEGRIDADE:
            return None
        raise


def obter_ranking(limite: int = 10) -> list[dict]:
    if not _id_valido(limite):
        return []
    return _listar(
        """
        SELECT u.id, u.nome, COALESCE(SUM(t.pontos_ganhos), 0) AS pontos
        FROM usuario u LEFT JOIN tentativa t ON t.id_usuario = u.id
        GROUP BY u.id, u.nome
        ORDER BY pontos DESC, u.nome, u.id
        LIMIT %s
        """,
        (limite,),
    )


def limpar_historico_usuario(id_usuario: int) -> bool:
    return _id_valido(id_usuario) and _gravar("DELETE FROM tentativa WHERE id_usuario = %s", (id_usuario,))


# A missão tem encontros próprios. As perguntas sorteadas do quiz não definem o roteiro.
def listar_encontros_campo(bioma: str) -> list[dict]:
    return _listar("""
        SELECT e.codigo, e.titulo FROM encontro_campo e
        JOIN bioma b ON b.id = e.id_bioma JOIN animal a ON a.id = e.id_animal
        WHERE b.nome = %s AND b.arquivado_em IS NULL AND a.arquivado_em IS NULL
        ORDER BY e.ordem
    """, (bioma,))


def anotar_campo(id_usuario: int, encontro: str, chave: str, texto: str) -> None:
    with abrir_cursor(escrita=True) as cursor:
        cursor.execute("""
            INSERT INTO nota_campo (id_usuario, encontro, chave, texto) VALUES (%s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE chave = nota_campo.chave
        """, (id_usuario, encontro, chave, texto))


def listar_rotas_concluidas(id_usuario: int) -> set[str]:
    registros = _listar(
        "SELECT encontro FROM nota_campo WHERE id_usuario = %s AND chave = 'rota-concluida'",
        (id_usuario,),
    )
    return {registro["encontro"] for registro in registros}


def ler_diario_campo(id_usuario: int, id_animal: int | None = None) -> list[dict]:
    sql = """
        SELECT b.nome AS bioma, e.titulo, n.texto FROM nota_campo n
        JOIN encontro_campo e ON e.codigo = n.encontro JOIN bioma b ON b.id = e.id_bioma
        WHERE n.id_usuario = %s
    """
    params = (id_usuario,)
    if id_animal is not None:
        sql += " AND e.id_animal = %s AND n.chave <> 'rota-concluida'"
        params += (id_animal,)
    return _listar(sql + " ORDER BY n.anotado_em, n.encontro, n.chave", params)
