import os
from dotenv import load_dotenv
import mysql.connector 

load_dotenv()

# Função para estabelecer a conexão com o banco de dados
# Os valores do banco são carregados a partir de uma variável de ambiente (arquivo .env)

conexao = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )
print("Conexão com o banco de dados estabelecida com sucesso!")