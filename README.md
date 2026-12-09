# ZooQuiz

Aplicacao de perguntas e respostas executada exclusivamente no terminal, usando Python e MySQL.

## Requisitos

- Python 3.10 ou superior.
- MySQL 8.0.16 ou superior.
- Banco `zooquiz` criado e inicializado com o `schema.sql` do projeto.

## Instalacao

No terminal, dentro da pasta do projeto:

```bash
python -m venv .venv
```

Ative o ambiente virtual:

- Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
- Windows CMD: `.venv\\Scripts\\activate.bat`
- Linux/macOS: `source .venv/bin/activate`

Instale as dependencias:

```bash
python -m pip install -r requirements.txt
```

Crie um arquivo `.env` copiando `.env.example` e informe as credenciais locais do MySQL:

```env
DB_HOST=localhost
DB_USER=zooquiz
DB_PASSWORD=sua_senha
DB_NAME=zooquiz
```

O usuario MySQL informado precisa ter permissao de leitura e escrita nas tabelas do banco.

## Banco de dados

Para uma instalacao nova, crie o banco e importe `schema.sql` usando seu cliente MySQL. Exemplo:

```sql
CREATE DATABASE zooquiz CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_as_ci;
```

Depois, no terminal:

```bash
mysql -h localhost -u zooquiz -p zooquiz < schema.sql
```

**Importante:** se o banco ja existe e contem dados, nao execute `schema.sql` novamente sem antes avaliar o script: ele cria tabelas e insere registros iniciais. O `main.py` nao cria, apaga nem altera a estrutura do banco. Ele apenas consulta os dados e grava respostas nas tabelas existentes.

## Executar

```bash
python main.py
```

## Menu

1. Iniciar partida: identifica/cadastra o jogador, apresenta perguntas ainda nao respondidas por ele e registra cada resposta.
2. Consultar animais: lista os animais e seus biomas associados.
3. Consultar biomas: lista os biomas cadastrados.
4. Ver ranking: soma a pontuacao registrada em `Respostas_Usuarios`.
0. Sair.

## Integracao e persistencia

- `main.py`: menu principal e integracao dos modulos.
- `conexao.py`: conexao e gerenciamento de cursores MySQL.
- `database.py`: operacoes de leitura e escrita usadas pelo sistema.
- `perguntas.py`: consulta e organizacao das alternativas.
- `respostas.py`: validacao e correcao das respostas.
- `jogadores.py`: modulo legado independente em memoria; o fluxo integrado do menu utiliza `Usuarios` e `Respostas_Usuarios` do MySQL por meio de `database.py`, para manter os dados persistentes.

O sistema respeita a regra de uma resposta por jogador para cada pergunta, definida pela restricao unica existente no banco. Perguntas ja respondidas nao sao selecionadas novamente para aquele jogador.
