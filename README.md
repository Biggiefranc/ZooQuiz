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

Importe a estrutura e depois os dados no terminal.

```bash
mysql -h localhost -u zooquiz -p zooquiz < schema.sql
mysql -h localhost -u zooquiz -p zooquiz < primeiroCadastro.sql
mysql -h localhost -u zooquiz -p zooquiz < cadastrosBanco.sql
```

`schema.sql` cria só a estrutura. As duas cargas cadastram 12 animais e 43 perguntas no total.
Elas encontram os biomas pelo nome, os animais pelo nome científico e as perguntas pelo código
da carga. É possível executá-las novamente e preservar perguntas já cadastradas.

### Banco existente

Faça um backup antes de migrar um banco legado e feche o jogo durante a troca das tabelas.
O usuário do MySQL precisa ter permissão para criar bancos e mover tabelas.

```bash
python migrar_banco.py
python migrar_banco.py --aplicar
```

O primeiro comando prepara e valida uma cópia. O segundo prepara uma nova cópia, verifica se o
legado permaneceu igual durante a preparação e troca as tabelas no banco indicado por `DB_NAME`.
As tabelas anteriores ficam em um banco separado, com o nome mostrado na saída.

Quando o banco tiver os vínculos incorretos da carga antiga com IDs fixos, use
`--corrigir-vinculos-carga` para aplicar os biomas oficiais da carga às espécies conhecidas.
Os usuários, as perguntas e os pontos históricos são preservados. A data e a alternativa marcada
ficam desconhecidas nos registros antigos.

### Estrutura do banco

- `animal_bioma` liga cada animal aos seus biomas. Use `vincular_animal_bioma()` para adicionar vínculos.
- Cada `pergunta` tem opções em `alternativa`. O gabarito usa o ID da opção naquela pergunta.
  O terminal embaralha as opções e atribui letras depois do sorteio.
- `tentativa` registra uma resposta por usuário e pergunta, os pontos ganhos e a data. O ranking
  soma os pontos já gravados. O resumo da rodada usa os mesmos valores.
- `arquivar_bioma()`, `arquivar_animal()` e `arquivar_pergunta()` retiram conteúdo da seleção e
  preservam o histórico. As funções antigas `deletar_*` desses três tipos também arquivam.
- A collation padrão é `utf8mb4_0900_ai_ci`. Os nomes únicos de biomas e usuários distinguem acentos
  para preservar as regras de identidade do cadastro.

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

O cadastro aceita de duas a 26 alternativas, com letras de A a Z. Na edição, ao omitir
`alternativas` ou `dificuldade`, o CRUD preserva os valores já gravados. Quando a pergunta já tem
tentativas, cadastre outra pergunta para alterar o enunciado, as opções, o gabarito ou o animal.

## Executar

```bash
python main.py
```

Defina `DB_DEBUG=1` no `.env` para ver os prints de conexão e de erros do banco durante a depuração.

## Menu

1. Iniciar partida: identifica/cadastra o jogador, apresenta perguntas ainda nao respondidas por ele e registra cada resposta.
2. Consultar animais: lista os animais e seus biomas associados.
3. Consultar biomas: lista os biomas cadastrados.
4. Ver ranking: soma os pontos registrados em `tentativa`.
0. Sair.

## Integracao e persistencia

- `main.py`: menu principal e integracao dos modulos.
- `conexao.py`: conexao e gerenciamento de cursores MySQL.
- `database.py`: operacoes de leitura e escrita usadas pelo sistema.
- `perguntas.py`: sorteio das letras das alternativas.
- `respostas.py`: validação da letra digitada.
- `migrar_banco.py`: migração e conferência do banco legado.

O sistema respeita a regra de uma resposta por jogador para cada pergunta, definida pela restricao unica existente no banco. Perguntas ja respondidas nao sao selecionadas novamente para aquele jogador.
