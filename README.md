# ZooQuiz

Camada de banco do quiz de terminal. Use Python 3.10 ou superior e MySQL 8.0.16 ou superior.

## Configuração

Instale as dependências com `python -m pip install mysql-connector-python python-dotenv` e copie
`.env.example` para `.env`. Preencha as credenciais do seu MySQL no arquivo local.

Para um banco novo, crie o banco configurado em `DB_NAME` e importe `schema.sql`.

```sh
mysql -h localhost -u zooquiz -p zooquiz < schema.sql
```

Para um banco criado com o schema anterior, faça um backup, pare o jogo e, em uma nova conexão, importe a migração.

```sh
mysql -h localhost -u zooquiz -p zooquiz < migracao_integridade.sql
```

A migração mantém os IDs, as respostas e os pontos gravados. Se a checagem rejeitar dados legados,
resolva os nomes duplicados ou as pontuações negativas indicadas pela restrição e execute novamente.

## Uso no terminal

- Importe as funções de `database.py`. Cadastre biomas, depois animais e depois perguntas.
- `cadastrar_ou_buscar_usuario(nome)` devolve o usuário existente ou recém-cadastrado.
  Nomes de jogadores e biomas ignoram maiúsculas e minúsculas e distinguem acentos.
- Compare a resposta do jogador com o gabarito e passe o resultado booleano para
  `registrar_resposta_usuario(id_usuario, id_pergunta, acertou)`.
- Cada jogador tem uma tentativa por pergunta. Excluir uma pergunta respondida ou seu animal ou bioma
  devolve `False` e preserva o histórico. Excluir um jogador ou limpar seu histórico remove seus pontos.
- O CRUD devolve `False` para entradas inválidas, registros inexistentes ou conflitos de integridade
  previstos. Uma atualização com os mesmos valores devolve `True` se o registro existe.
  Para tratar falhas de conexão e de SQL no terminal, capture `mysql.connector.Error`.
