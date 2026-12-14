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
da carga. Para atualizar uma instalação existente, execute `python migrar_banco.py --aplicar`.
Em bancos que já têm a tabela `tentativa`, esse comando acrescenta a coluna `explicacao` quando
necessário, cria as tabelas de campo e sincroniza as duas cargas. O sufixo `@2` identifica a segunda edição da pergunta. A publicação
arquiva a edição anterior com suas alternativas e tentativas. Cada jogador pontua uma única
vez por pergunta, mesmo quando há mais de uma edição. Reexecutar a carga preserva o histórico.

### Banco existente

Faça um backup antes de migrar um banco legado e feche o jogo durante a troca das tabelas.
O usuário do MySQL precisa ter permissão para criar bancos e mover tabelas.

```bash
python migrar_banco.py
python migrar_banco.py --aplicar
```

Para o esquema legado, o primeiro comando prepara e valida uma cópia. O segundo prepara uma nova cópia, verifica se o
legado permaneceu igual durante a preparação e troca as tabelas no banco indicado por `DB_NAME`.
As tabelas anteriores ficam em um banco separado, com o nome mostrado na saída.

Para um banco com as tabelas antigas, a migração também confere o histórico original.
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
    explicacao="As ariranhas caçam nos rios e a maior parte de sua dieta vem da pesca.",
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

Na abertura, as letras coloridas de ZooQuiz aparecem uma a uma. Depois da última letra, o menu exibe o letreiro ASCII clássico em sua cor padrão. Na expedição, a câmera e o corredor de vegetação também têm movimento. Para jogar com as gravuras paradas, defina `ZOOQUIZ_ANIMACOES=0` no ambiente ou no `.env`. A variável `NO_COLOR` desativa as cores. Com entrada ou saída redirecionada, o jogo exibe o quadro final diretamente.

## Menu

1. Iniciar partida. Até dez perguntas inéditas por perfil, distribuídas por espécie e dificuldade. Após responder, o jogador vê a explicação e os biomas. O resumo oferece treino dos erros da rodada.
2. Consultar animais. Escolha uma ficha e digite D para consultar as descobertas feitas por um perfil.
3. Consultar biomas. Escolha um bioma para explorar suas espécies e abrir as fichas.
4. Ver pontos acumulados. O ranking soma as primeiras tentativas confirmadas no modo clássico.
5. Revisar meus erros. Refaça as perguntas cuja escolha original foi registrada como incorreta. A revisão usa a edição ativa e não altera o placar. Respostas legadas sem escolha conhecida ficam fora dessa lista.
6. Duelo local. Dois jogadores respondem às mesmas cinco perguntas (ou às disponíveis). As letras ficam ocultas num terminal interativo. Cada questão vale depois que ambos respondem e o placar do duelo é independente do ranking geral.

7. Expedições. Entre com seu perfil, escolha um bioma e percorra uma rota de cinco paradas. Digite `D` na base para reler o diário de campo.

Digite `0` para sair.

## Expedições

- **Cerrado**: *O visitante das 06h14* amplia a investigação do lobo-guará. *O banquete dos cupinzeiros* acompanha o tamanduá-bandeira.
- **Amazônia**: em *O rio entrou na floresta*, siga registros do boto e compare o rio em épocas diferentes.
- **Caatinga**: em *A nascente atrás da pedra*, observe o soldadinho-do-araripe perto da água e o tatu-bola no trecho seco.
- **Mata Atlântica**: em *Entre duas copas*, mapeie registros dos micos e do muriqui.
- **Pantanal**: em *Onde a água deixou marcas*, compare os registros do tuiuiú e das ariranhas.
- **Pampa**: em *O campo que dá sinais*, trace um desvio ao redor do ninho do quero-quero e acompanhe um graxaim.

Você escolhe duas cartas ao sair. A garrafa recupera fôlego, a bússola deixa a próxima ação detalhada gratuita e o binóculo registra as duas observações da parada. Digite `M` para abrir a mochila durante uma observação. Cada saída tem um evento no ponto de apoio, onde você pode descansar ou pegar uma carta. Há sempre uma ação gratuita para continuar a trilha.

Os registros e as rotas concluídas ficam no diário do perfil. Sair no meio preserva as anotações já feitas. Uma nova saída começa na primeira parada e permite registrar outras observações. As cartas e o fôlego valem só para a saída atual.

Em uma instalação existente, execute `python migrar_banco.py --aplicar` para carregar as paradas. Os textos e as escolhas das rotas ficam em `roteiros_campo.py`. Os encontros clássicos ficam em `expedicao.py`. Os locais e as espécies, em `encontro_campo`, ligam os registros às fichas do catálogo.

As cenas e os registros de campo são fictícios. As expedições aproveitam informações sobre hábitos e ambientes das espécies. [Smithsonian sobre o tamanduá-bandeira](https://nationalzoo.si.edu/animals/giant-anteater), [WWF Brasil sobre os botos de rio](https://www.wwf.org.br/nosso_trabalho/botos_da_america_do_sul/), [ICMBio sobre o soldadinho-do-araripe](https://www.gov.br/icmbio/pt-br/assuntos/biodiversidade/pan/pan-soldadinho-do-araripe/2-ciclo/pan-soldadinho-do-araripe-sumario.pdf), [Associação Mico-Leão-Dourado sobre corredores](https://micoleao.org.br/mico-leao-dourado-vai-ganhar-corredor-entre-duas-maiores-areas-de-floresta/), [estudo sobre os tuiuiús e a cheia](https://www.scielo.br/j/zool/a/NSXxybKyhGMJyZtsdftSywG/?lang=en) e [Secretaria da Educação de Curitiba sobre o quero-quero](https://educacao.curitiba.pr.gov.br/conteudo/quero-quero/12873).

## Integracao e persistencia

- `main.py`: menu principal e integracao dos modulos.
- `conexao.py`: conexao e gerenciamento de cursores MySQL.
- `database.py`: operacoes de leitura e escrita usadas pelo sistema.
- `perguntas.py`: sorteio das letras das alternativas.
- `respostas.py`: validação da letra digitada.
- `migrar_banco.py`: migração e conferência do banco legado.

O sistema respeita a regra de uma resposta por jogador para cada pergunta, definida pela restricao unica existente no banco. Perguntas ja respondidas nao sao selecionadas novamente para aquele jogador.
