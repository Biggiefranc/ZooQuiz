import os
from contextlib import contextmanager, suppress

import mysql.connector
from dotenv import load_dotenv
from mysql.connector import Error
from mysql.connector.constants import ClientFlag

load_dotenv()


def conectar():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        client_flags=[ClientFlag.FOUND_ROWS],
    )


@contextmanager
def abrir_cursor(escrita: bool = False):
    conexao = conectar()
    cursor = None
    try:
        cursor = conexao.cursor(dictionary=True, buffered=True)
        yield cursor
        if escrita:
            conexao.commit()
    except Error:
        if escrita:
            with suppress(Error):
                conexao.rollback()
        raise
    finally:
        try:
            if cursor is not None:
                with suppress(Error):
                    cursor.close()
        finally:
            with suppress(Error):
                conexao.close()
