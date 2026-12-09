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

Para uma instalação nova, crie o banco usando seu cliente MySQL.

```sql
CREATE DATABASE zooquiz CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_as_ci;
```

Importe o schema e a carga de animais no terminal.

```bash
mysql -h localhost -u zooquiz -p zooquiz < schema.sql
mysql -h localhost -u zooquiz -p zooquiz < carga_animais.sql
```

O schema inclui as dez perguntas originais. A carga adiciona seis perguntas sobre lobo-guará,
tamanduá-bandeira e ariranha. Ela pode ser executada novamente sem repetir os registros.

### Banco existente

Se o banco já usa o schema atual, execute apenas `carga_animais.sql` para carregar os animais adicionais.
Para testar esta versão mantendo um banco antigo intacto, crie outro banco e aponte `DB_NAME` para ele.
Se precisar manter o histórico no banco antigo, atualize sua estrutura antes de usá-lo com esta versão.

### Cadastrar uma pergunta pelo Python

Cadastre o bioma e o animal primeiro. Use o ID retornado por `listar_animais()` como `id_animal`.

```python
from database import criar_pergunta

criar_pergunta(
    "Qual alimento é a base da dieta da ariranha?",
    "B",
    id_animal,
    pontuacao=10,
    alternativas=("Frutos de palmeiras", "Peixes", "Raízes aquáticas", "Insetos"),
    dificuldade="Facil",
)
```

Na edição, ao omitir `alternativas` ou `dificuldade`, o CRUD preserva os valores já gravados.

## Executar

```bash
python main.py
```

Defina `DB_DEBUG=1` no `.env` para ver os prints de conexão e de erros do banco durante a depuração.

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
