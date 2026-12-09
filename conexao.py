import os
from contextlib import contextmanager, suppress

import mysql.connector
from dotenv import load_dotenv
from mysql.connector import Error, IntegrityError, errorcode
from mysql.connector.constants import ClientFlag

load_dotenv()

CONFLITOS_DE_INTEGRIDADE = (
    errorcode.ER_DUP_ENTRY,
    errorcode.ER_NO_REFERENCED_ROW_2,
    errorcode.ER_ROW_IS_REFERENCED_2,
)


# Função para estabelecer a conexão com o banco de dados.
# Os valores do banco são carregados das variáveis de ambiente ou do arquivo .env.
def conectar():
    depurar = os.getenv("DB_DEBUG") == "1"
    try:
        conexao = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME"),
            client_flags=[ClientFlag.FOUND_ROWS],
        )
    except Error as erro:
        if depurar:
            print(f"Erro ao conectar o banco de dados. {erro}")
        raise

    if depurar:
        print("Banco de dados conectado")
    return conexao


@contextmanager
def abrir_cursor(escrita: bool = False):
    conexao = conectar()
    cursor = None
    try:
        cursor = conexao.cursor(dictionary=True, buffered=True)
        yield cursor
        if escrita:
            conexao.commit()
    except Error as erro:
        if escrita:
            with suppress(Error):
                conexao.rollback()
        if os.getenv("DB_DEBUG") == "1":
            print(f"Erro na operação do banco. {erro}")
        raise
    finally:
        try:
            if cursor is not None:
                with suppress(Error):
                    cursor.close()
        finally:
            with suppress(Error):
                conexao.close()


# Funções auxiliares de leitura e escrita usadas pelo CRUD.
def consultar(sql, params=()):
    with abrir_cursor() as cursor:
        cursor.execute(sql, params)
        return cursor.fetchall()


def gravar(sql, params):
    try:
        with abrir_cursor(escrita=True) as cursor:
            cursor.execute(sql, params)
            return cursor.rowcount > 0
    except IntegrityError as erro:
        if erro.errno in CONFLITOS_DE_INTEGRIDADE:
            return False
        raise
