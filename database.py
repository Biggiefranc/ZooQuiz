from conexao import conectar

# ==========================================
# FUNÇÕES AUXILIARES (Motor do Banco)
# ==========================================

def _executar_leitura(sql: str, params: tuple = (), um_registro: bool = False):
    conn = conectar()
    if conn is None:
        return None if um_registro else []
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(sql, params)
        return cursor.fetchone() if um_registro else cursor.fetchall()
    except Exception as e:
        print(f"Erro na consulta: {e}")
        return None if um_registro else []
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


def _executar_escrita(sql: str, params: tuple = ()) -> bool:
    conn = conectar()
    if conn is None:
        return False
    try:
        cursor = conn.cursor()
        cursor.execute(sql, params)
        conn.commit()
        return cursor.rowcount > 0
    except Exception as e:
        print(f"Erro na operação: {e}")
        return False
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


# ==========================================
# 1. CRUD: BIOMA
# ==========================================

def criar_bioma(nome: str, descricao: str = None) -> bool:
    if not nome or not nome.strip():
        return False
    nome_limpo = nome.strip()
    if _executar_leitura("SELECT id FROM Bioma WHERE LOWER(nome) = LOWER(%s)", (nome_limpo,), True):
        print(f"Bioma '{nome_limpo}' já existe.")
        return False
    return _executar_escrita("INSERT INTO Bioma (nome, descricao) VALUES (%s, %s)", (nome_limpo, descricao))

def listar_biomas() -> list[dict]:
    return _executar_leitura("SELECT * FROM Bioma ORDER BY nome ASC")

def atualizar_bioma(bioma_id: int, nome: str, descricao: str = None) -> bool:
    if not nome or not nome.strip():
        return False
    return _executar_escrita("UPDATE Bioma SET nome = %s, descricao = %s WHERE id = %s", (nome.strip(), descricao, bioma_id))

def deletar_bioma(bioma_id: int) -> bool:
    return _executar_escrita("DELETE FROM Bioma WHERE id = %s", (bioma_id,))


# ==========================================
# 2. CRUD: ANIMAL (FK: id_bioma)
# ==========================================

def criar_animal(nome: str, id_bioma: int, nome_cientifico: str = None, descricao: str = None) -> bool:
    if not nome or not nome.strip():
        return False
    # Regra de negócio: verifica se o Bioma informado existe antes de inserir
    if not _executar_leitura("SELECT id FROM Bioma WHERE id = %s", (id_bioma,), True):
        print("Erro: Bioma informado não existe.")
        return False
    return _executar_escrita(
        "INSERT INTO Animal (nome, nome_cientifico, descricao, id_bioma) VALUES (%s, %s, %s, %s)",
        (nome.strip(), nome_cientifico, descricao, id_bioma)
    )

def listar_animais(id_bioma: int = None) -> list[dict]:
    # Se passar id_bioma, filtra por bioma; se não passar, traz todos com o nome do bioma (JOIN)
    if id_bioma:
        return _executar_leitura("SELECT * FROM Animal WHERE id_bioma = %s ORDER BY nome ASC", (id_bioma,))
    sql = """
        SELECT a.*, b.nome AS nome_bioma 
        FROM Animal a 
        JOIN Bioma b ON a.id_bioma = b.id 
        ORDER BY a.nome ASC
    """
    return _executar_leitura(sql)

def atualizar_animal(animal_id: int, nome: str, id_bioma: int, nome_cientifico: str = None, descricao: str = None) -> bool:
    if not nome or not nome.strip():
        return False
    return _executar_escrita(
        "UPDATE Animal SET nome = %s, nome_cientifico = %s, descricao = %s, id_bioma = %s WHERE id = %s",
        (nome.strip(), nome_cientifico, descricao, id_bioma, animal_id)
    )

def deletar_animal(animal_id: int) -> bool:
    return _executar_escrita("DELETE FROM Animal WHERE id = %s", (animal_id,))


# ==========================================
# 3. CRUD: PERGUNTAS (FK: id_animal)
# ==========================================

def criar_pergunta(enunciado: str, resposta: str, id_animal: int, pontuacao: int = 10) -> bool:
    if not enunciado or not enunciado.strip() or not resposta or not resposta.strip():
        return False
    # Regra de negócio: pontuação não pode ser negativa e o animal precisa existir
    if pontuacao < 0:
        print("Erro: Pontuação não pode ser negativa.")
        return False
    if not _executar_leitura("SELECT id FROM Animal WHERE id = %s", (id_animal,), True):
        print("Erro: Animal informado não existe.")
        return False
    return _executar_escrita(
        "INSERT INTO Perguntas (enunciado, resposta, pontuacao, id_animal) VALUES (%s, %s, %s, %s)",
        (enunciado.strip(), resposta.strip(), pontuacao, id_animal)
    )

def listar_perguntas_por_bioma(id_bioma: int = None) -> list[dict]:
    # Traz as perguntas já ligadas ao animal e ao bioma (útil para sortear o quiz no terminal)
    if id_bioma:
        sql = """
            SELECT p.*, a.nome AS animal, b.nome AS bioma
            FROM Perguntas p
            JOIN Animal a ON p.id_animal = a.id
            JOIN Bioma b ON a.id_bioma = b.id
            WHERE b.id = %s
        """
        return _executar_leitura(sql, (id_bioma,))
    return _executar_leitura("SELECT * FROM Perguntas")

def atualizar_pergunta(pergunta_id: int, enunciado: str, resposta: str, pontuacao: int, id_animal: int) -> bool:
    if pontuacao < 0 or not enunciado.strip() or not resposta.strip():
        return False
    return _executar_escrita(
        "UPDATE Perguntas SET enunciado = %s, resposta = %s, pontuacao = %s, id_animal = %s WHERE id = %s",
        (enunciado.strip(), resposta.strip(), pontuacao, id_animal, pergunta_id)
    )

def deletar_pergunta(pergunta_id: int) -> bool:
    return _executar_escrita("DELETE FROM Perguntas WHERE id = %s", (pergunta_id,))


# ==========================================
# 4. CRUD: USUARIOS
# ==========================================

def cadastrar_ou_buscar_usuario(nome: str) -> dict | None:
    """Regra de negócio: Se o jogador já existe, retorna ele; se não, cadastra e retorna."""
    if not nome or not nome.strip():
        return None
    nome_limpo = nome.strip()
    usuario = _executar_leitura("SELECT * FROM Usuarios WHERE LOWER(nome) = LOWER(%s)", (nome_limpo,), True)
    if usuario:
        return usuario
    if _executar_escrita("INSERT INTO Usuarios (nome) VALUES (%s)", (nome_limpo,)):
        return _executar_leitura("SELECT * FROM Usuarios WHERE LOWER(nome) = LOWER(%s)", (nome_limpo,), True)
    return None

def listar_usuarios() -> list[dict]:
    return _executar_leitura("SELECT * FROM Usuarios ORDER BY nome ASC")

def atualizar_usuario(usuario_id: int, novo_nome: str) -> bool:
    if not novo_nome or not novo_nome.strip():
        return False
    return _executar_escrita("UPDATE Usuarios SET nome = %s WHERE id = %s", (novo_nome.strip(), usuario_id))

def deletar_usuario(usuario_id: int) -> bool:
    return _executar_escrita("DELETE FROM Usuarios WHERE id = %s", (usuario_id,))


# ==========================================
# 5. CRUD & REGRAS: RESPOSTAS_USUARIOS (FKs: id_usuario, id_perguntas)
# ==========================================

def registrar_resposta_usuario(id_usuario: int, id_pergunta: int, acertou: bool) -> bool:
    """
    Regra de negócio: Busca quanto vale a pergunta no banco. 
    Se o usuário acertou, salva os pontos; se errou, salva 0.
    """
    pergunta = _executar_leitura("SELECT pontuacao FROM Perguntas WHERE id = %s", (id_pergunta,), True)
    if not pergunta:
        print("Erro: Pergunta não encontrada.")
        return False

    pontos_ganhos = pergunta["pontuacao"] if acertou else 0

    return _executar_escrita(
        "INSERT INTO Respostas_Usuarios (id_usuario, id_perguntas, pontuacao_total) VALUES (%s, %s, %s)",
        (id_usuario, id_pergunta, pontos_ganhos)
    )

def obter_ranking(limite: int = 10) -> list[dict]:
    """Soma a pontuacao_total de cada usuário para montar o placar geral no terminal."""
    sql = """
        SELECT u.id, u.nome, COALESCE(SUM(r.pontuacao_total), 0) AS pontos
        FROM Usuarios u
        LEFT JOIN Respostas_Usuarios r ON u.id = r.id_usuario
        GROUP BY u.id, u.nome
        ORDER BY pontos DESC
        LIMIT %s
    """
    return _executar_leitura(sql, (limite,))

def limpar_historico_usuario(id_usuario: int) -> bool:
    return _executar_escrita("DELETE FROM Respostas_Usuarios WHERE id_usuario = %s", (id_usuario,))
