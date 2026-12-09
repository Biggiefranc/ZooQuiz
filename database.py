from mysql.connector import IntegrityError, errorcode

from conexao import abrir_cursor

MAX_INT = 2_147_483_647
CONFLITOS_DE_INTEGRIDADE = (
    errorcode.ER_DUP_ENTRY,
    errorcode.ER_NO_REFERENCED_ROW_2,
    errorcode.ER_ROW_IS_REFERENCED_2,
)


def _listar(sql, params=()):
    with abrir_cursor() as cursor:
        cursor.execute(sql, params)
        return cursor.fetchall()


def _gravar(sql, params):
    try:
        with abrir_cursor(escrita=True) as cursor:
            cursor.execute(sql, params)
            return cursor.rowcount > 0
    except IntegrityError as erro:
        if erro.errno in CONFLITOS_DE_INTEGRIDADE:
            return False
        raise


def _id_valido(valor):
    return type(valor) is int and 0 < valor <= MAX_INT


def _texto_valido(valor, limite):
    return isinstance(valor, str) and 0 < len(valor.strip()) <= limite


def _pergunta_valida(enunciado, resposta, pontuacao):
    return (
        isinstance(enunciado, str)
        and 0 < len(enunciado.strip().encode("utf-8")) <= 65_535
        and _texto_valido(resposta, 255)
        and type(pontuacao) is int
        and 0 <= pontuacao <= MAX_INT
    )


def _listar_por_bioma(sql, id_bioma, ordem):
    if id_bioma is None:
        return _listar(f"{sql} ORDER BY {ordem}")
    if not _id_valido(id_bioma):
        return []
    return _listar(f"{sql} WHERE b.id = %s ORDER BY {ordem}", (id_bioma,))


def criar_bioma(nome: str, descricao: str | None = None) -> bool:
    if not _texto_valido(nome, 100):
        return False
    sql = "INSERT INTO Bioma (nome, descricao) VALUES (%s, %s)"
    return _gravar(sql, (nome.strip(), descricao))


def listar_biomas() -> list[dict]:
    return _listar("SELECT * FROM Bioma ORDER BY nome, id")


def atualizar_bioma(bioma_id: int, nome: str, descricao: str | None = None) -> bool:
    if not _id_valido(bioma_id) or not _texto_valido(nome, 100):
        return False
    sql = "UPDATE Bioma SET nome = %s, descricao = %s WHERE id = %s"
    return _gravar(sql, (nome.strip(), descricao, bioma_id))


def deletar_bioma(bioma_id: int) -> bool:
    return _id_valido(bioma_id) and _gravar("DELETE FROM Bioma WHERE id = %s", (bioma_id,))


def criar_animal(
    nome: str, id_bioma: int, nome_cientifico: str | None = None, descricao: str | None = None,
) -> bool:
    if not _id_valido(id_bioma) or not _texto_valido(nome, 100):
        return False
    sql = "INSERT INTO Animal (nome, nome_cientifico, descricao, id_bioma) VALUES (%s, %s, %s, %s)"
    return _gravar(sql, (nome.strip(), nome_cientifico, descricao, id_bioma))


def listar_animais(id_bioma: int | None = None) -> list[dict]:
    sql = "SELECT a.*, b.nome AS nome_bioma FROM Animal a JOIN Bioma b ON b.id = a.id_bioma"
    return _listar_por_bioma(sql, id_bioma, "a.nome, a.id")


def atualizar_animal(
    animal_id: int, nome: str, id_bioma: int,
    nome_cientifico: str | None = None, descricao: str | None = None,
) -> bool:
    if not (_id_valido(animal_id) and _id_valido(id_bioma) and _texto_valido(nome, 100)):
        return False
    sql = "UPDATE Animal SET nome = %s, nome_cientifico = %s, descricao = %s, id_bioma = %s WHERE id = %s"
    return _gravar(sql, (nome.strip(), nome_cientifico, descricao, id_bioma, animal_id))


def deletar_animal(animal_id: int) -> bool:
    return _id_valido(animal_id) and _gravar("DELETE FROM Animal WHERE id = %s", (animal_id,))


def criar_pergunta(enunciado: str, resposta: str, id_animal: int, pontuacao: int = 10) -> bool:
    if not _id_valido(id_animal) or not _pergunta_valida(enunciado, resposta, pontuacao):
        return False
    sql = "INSERT INTO Perguntas (enunciado, resposta, pontuacao, id_animal) VALUES (%s, %s, %s, %s)"
    return _gravar(sql, (enunciado.strip(), resposta.strip(), pontuacao, id_animal))


def listar_perguntas_por_bioma(id_bioma: int | None = None) -> list[dict]:
    sql = """
        SELECT p.*, a.nome AS animal, b.nome AS bioma
        FROM Perguntas p
        JOIN Animal a ON a.id = p.id_animal
        JOIN Bioma b ON b.id = a.id_bioma
    """
    return _listar_por_bioma(sql, id_bioma, "p.id")


def atualizar_pergunta(
    pergunta_id: int, enunciado: str, resposta: str, pontuacao: int, id_animal: int,
) -> bool:
    if not (_id_valido(pergunta_id) and _id_valido(id_animal)):
        return False
    if not _pergunta_valida(enunciado, resposta, pontuacao):
        return False
    sql = """
        UPDATE Perguntas SET enunciado = %s, resposta = %s, pontuacao = %s, id_animal = %s
        WHERE id = %s
    """
    return _gravar(sql, (enunciado.strip(), resposta.strip(), pontuacao, id_animal, pergunta_id))


def deletar_pergunta(pergunta_id: int) -> bool:
    return _id_valido(pergunta_id) and _gravar("DELETE FROM Perguntas WHERE id = %s", (pergunta_id,))


def cadastrar_ou_buscar_usuario(nome: str) -> dict | None:
    if not _texto_valido(nome, 100):
        return None
    with abrir_cursor(escrita=True) as cursor:
        params = (nome.strip(),)
        cursor.execute("INSERT INTO Usuarios (nome) VALUES (%s) ON DUPLICATE KEY UPDATE id = id", params)
        cursor.execute("SELECT id, nome FROM Usuarios WHERE nome = %s", params)
        return cursor.fetchone()


def listar_usuarios() -> list[dict]:
    return _listar("SELECT * FROM Usuarios ORDER BY nome, id")


def atualizar_usuario(usuario_id: int, novo_nome: str) -> bool:
    if not _id_valido(usuario_id) or not _texto_valido(novo_nome, 100):
        return False
    return _gravar("UPDATE Usuarios SET nome = %s WHERE id = %s", (novo_nome.strip(), usuario_id))


def deletar_usuario(usuario_id: int) -> bool:
    return _id_valido(usuario_id) and _gravar("DELETE FROM Usuarios WHERE id = %s", (usuario_id,))


def registrar_resposta_usuario(id_usuario: int, id_pergunta: int, acertou: bool) -> bool:
    if not (_id_valido(id_usuario) and _id_valido(id_pergunta) and isinstance(acertou, bool)):
        return False
    sql = """
        INSERT INTO Respostas_Usuarios (id_usuario, id_perguntas, pontuacao_total)
        SELECT %s, id, CASE WHEN %s THEN pontuacao ELSE 0 END FROM Perguntas WHERE id = %s
    """
    return _gravar(sql, (id_usuario, acertou, id_pergunta))


def obter_ranking(limite: int = 10) -> list[dict]:
    if not _id_valido(limite):
        return []
    sql = """
        SELECT u.id, u.nome, COALESCE(SUM(r.pontuacao_total), 0) AS pontos
        FROM Usuarios u
        LEFT JOIN Respostas_Usuarios r ON r.id_usuario = u.id
        GROUP BY u.id, u.nome
        ORDER BY pontos DESC, u.nome, u.id
        LIMIT %s
    """
    return _listar(sql, (limite,))


def limpar_historico_usuario(id_usuario: int) -> bool:
    if not _id_valido(id_usuario):
        return False
    return _gravar("DELETE FROM Respostas_Usuarios WHERE id_usuario = %s", (id_usuario,))
