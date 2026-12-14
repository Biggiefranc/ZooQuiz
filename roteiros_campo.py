"""Missões fictícias inspiradas na fauna dos seis biomas brasileiros."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Acao:
    rotulo: str
    descoberta: str
    custo: int = 0


@dataclass(frozen=True)
class Parada:
    codigo: str
    cena: str
    acoes: tuple[Acao, Acao]


@dataclass(frozen=True)
class Rota:
    bioma: str
    titulo: str
    convite: str
    retorno: str
    paradas: tuple[Parada | str, ...]


ROTAS = (
    Rota(
        "Cerrado", "O visitante das 06h14",
        "Recupere uma foto incompleta, siga suas pistas e descubra quem ainda usa a trilha depois da clareira.",
        "Você volta com mais que um nome na foto. Agora sabe o que a trilha oferece e por onde a vida pode voltar a passar.",
        (
            "cerrado-camera", "cerrado-sementes",
            Parada(
                "cerrado-visita",
                "As fichas da manhã chegaram à base. Antes de seguir para a mata, falta decidir qual "
                "observação ajudaria a equipe a encontrar novos pontos de registro do lobo-guará.",
                (
                    Acao("Marcar as lobeiras já vistas no mapa",
                         "Marquei as lobeiras da saída. O mapa mostra onde repetir a busca sem começar do zero."),
                    Acao("Comparar os horários das fotos em dois pontos",
                         "Os registros no fim da tarde vieram de pontos diferentes. A mesma trilha apareceu "
                         "em mais de um trecho, então vale distribuir as próximas câmeras.", 2),
                ),
            ),
            "cerrado-corredor",
            Parada(
                "cerrado-retorno",
                "O corredor está desenhado. A equipe quer um jeito de verificar se o projeto deu certo.",
                (
                    Acao("Definir pontos fixos para as próximas fotos",
                         "Separei pontos nos dois lados e no corredor. Assim a equipe pode comparar os registros com o tempo."),
                    Acao("Propor uma comparação com uma clareira parecida",
                         "Sugeri registrar também uma clareira sem corredor. Fotos dos dois locais ajudam a entender "
                         "se as mudanças coincidem com a restauração.", 2),
                ),
            ),
        ),
    ),
    Rota(
        "Cerrado", "O banquete dos cupinzeiros",
        "Vá atrás de uma cauda em forma de bandeira e descubra por que uma refeição pode deixar várias pistas.",
        "Na base, desenhe um círculo em volta dos cupinzeiros no mapa. Seu próximo turno já tem um ponto de partida.",
        (
            Parada(
                "tamandua-bandeira",
                "Um animal atravessa o capim e some atrás de um murundu. Sobrou a imagem de uma cauda muito peluda.",
                (
                    Acao("Conferir a silhueta na ficha de campo",
                         "Reconheci a cauda em bandeira do tamanduá e anotei em qual sentido ele cruzou o campo."),
                    Acao("Rever o vídeo quadro a quadro no mirante",
                         "Além da cauda em bandeira, encontrei o focinho comprido e a faixa escura do ombro no vídeo.", 1),
                ),
            ),
            Parada(
                "tamandua-ninhos",
                "A câmera mostra o tamanduá parando junto a dois montes de terra antes de sair do quadro.",
                (
                    Acao("Registrar a posição dos montes",
                         "Marquei os cupinzeiros visitados. Há aberturas pequenas na superfície dos dois montes."),
                    Acao("Comparar a cena com o registro da véspera",
                         "Antes da visita, o monte estava fechado. O vídeo novo mostra o tamanduá abrindo "
                         "a superfície com as garras para alcançar os insetos.", 2),
                ),
            ),
            Parada(
                "tamandua-ritmo",
                "Em vez de ficar parado junto ao primeiro monte, o visitante segue para outro. "
                "Você tem dois trechos de vídeo para ler.",
                (
                    Acao("Montar a sequência das paradas",
                         "Observei visitas a mais de um cupinzeiro. Um único monte não conta a história toda."),
                    Acao("Medir o tempo de cada visita nas gravações",
                         "As paradas foram breves. Registrei uma busca que se espalha por vários pontos do campo.", 1),
                ),
            ),
            Parada(
                "tamandua-mapa",
                "Seu mapa agora tem um lado cheio de marcas e outro em branco. Duas decisões ajudam a organizar a busca.",
                (
                    Acao("Manter as câmeras nos pontos já conhecidos",
                         "O próximo turno pode confirmar se os mesmos cupinzeiros recebem novas visitas."),
                    Acao("Reservar também uma câmera para o lado sem registros",
                         "Dividi o esforço entre os montes conhecidos e a área em branco. Assim dá para encontrar novas visitas.", 2),
                ),
            ),
            Parada(
                "tamandua-relatorio",
                "De volta ao mirante, a câmera mostra o campo vazio. Hora de decidir como registrar esse trecho da manhã.",
                (
                    Acao("Anotar que a câmera não registrou o visitante",
                         "Registrei o horário e o ponto da câmera. Um trecho sem foto ainda faz parte da observação."),
                    Acao("Conferir o alcance da câmera no mapa",
                         "A trilha curva some do enquadramento. No relatório, marquei de onde um tamanduá poderia passar sem ser filmado.", 1),
                ),
            ),
        ),
    ),
    Rota(
        "Amazônia", "O rio entrou na floresta",
        "Siga as respirações de um boto e descubra como a água muda os caminhos da várzea.",
        "A fita de áudio volta com pouca coisa. O mapa volta cheio de caminhos que só existem quando a água sobe.",
        (
            Parada(
                "varzea-marca", "Na árvore da margem, uma linha clara fica bem acima da proa. O rio ainda está subindo.",
                (
                    Acao("Marcar o nível de hoje no caderno",
                         "Usei o mesmo tronco como referência para comparar o nível da água nas próximas visitas."),
                    Acao("Comparar a marca do tronco com uma foto da cheia",
                         "A foto da cheia mostra água entre as árvores onde agora há margem exposta.", 1),
                ),
            ),
            Parada(
                "varzea-respiro", "Puf! A água abre um círculo adiante do barco. Um segundo sopro vem de outro ponto.",
                (
                    Acao("Escutar com o barco parado",
                         "Anotei de onde vieram os sopros. Fiz o registro sem tentar seguir cada respiração."),
                    Acao("Usar o ponto de escuta à sombra da margem",
                         "Do ponto fixo, registrei um dorso rosado na saída de um canal. O horário ficou junto da localização.", 2),
                ),
            ),
            Parada(
                "varzea-atalho",
                "No mapa da seca o caminho entre as árvores termina em terra firme. De onde você está, há água até o fundo.",
                (
                    Acao("Desenhar o canal recém-aberto",
                         "O canal aparece com a subida da água e dá acesso a uma parte inundada da mata."),
                    Acao("Comparar as duas rotas no mapa",
                         "Guardei um mapa para cada nível do rio. A passagem que existe na cheia pode sumir na seca.", 2),
                ),
            ),
            Parada(
                "varzea-peixes", "O remo está quieto. Na entrada do canal, um cardume encosta por um instante na margem.",
                (
                    Acao("Anotar onde o cardume apareceu",
                         "Marquei a entrada do canal como ponto com peixes durante a observação."),
                    Acao("Cruzar essa observação com o horário dos sopros",
                         "Peixes e um boto foram vistos no mesmo canal. São registros que orientam a próxima busca.", 1),
                ),
            ),
            Parada(
                "varzea-estacoes", "A base pede um ponto para voltar na próxima estação. Há dois jeitos de organizar a comparação.",
                (
                    Acao("Reusar o ponto fixo na margem",
                         "Marquei a mesma árvore para comparar as visitas com o rio em níveis diferentes."),
                    Acao("Propor uma observação na margem e outra no canal",
                         "Escolhi dois locais para acompanhar como o uso do rio e da floresta inundada muda com a estação.", 2),
                ),
            ),
        ),
    ),
    Rota(
        "Caatinga", "A nascente atrás da pedra",
        "Siga a água na Chapada do Araripe e descubra o que dá para registrar na mata úmida e no terreno aberto.",
        "Chegam à base dois mapas que cabem no mesmo caderno. Um segue a água. O outro acompanha quem usa o chão seco.",
        (
            Parada(
                "araripe-caminho", "O sol bate nas pedras, mas uma faixa verde acompanha a encosta. Dali vem um som fino de água.",
                (
                    Acao("Marcar a mudança da vegetação",
                         "Desenhei onde o terreno seco dá lugar à mata úmida da encosta."),
                    Acao("Localizar a nascente pelo mapa da equipe",
                         "Encontrei a origem da água no mapa. A vegetação úmida acompanha o entorno da nascente.", 1),
                ),
            ),
            Parada(
                "araripe-topete", "Uma ave cruza uma abertura da mata e pousa perto da água. O vermelho do topete aparece entre folhas.",
                (
                    Acao("Esboçar o topete visto da trilha",
                         "Registrei o topete vermelho e a plumagem clara de um macho de soldadinho-do-araripe."),
                    Acao("Anotar o pouso e a distância até a nascente",
                         "Além de descrever o macho, marquei o trecho úmido onde pousou. A equipe ganhou um ponto de comparação.", 2),
                ),
            ),
            Parada(
                "araripe-agua", "A água contorna pedras, entra na folhagem e reaparece adiante. Você pode seguir seu caminho no mapa.",
                (
                    Acao("Marcar o trecho de mata junto à água",
                         "O registro mostra uma faixa úmida e vegetada ligada ao curso que sai da nascente."),
                    Acao("Comparar a saída da água com um trecho exposto",
                         "A borda aberta e a mata junto à nascente aparecem como ambientes diferentes no mesmo mapa.", 1),
                ),
            ),
            Parada(
                "caatinga-escudo", "No trecho seco, outra câmera mostra um animal baixo de carapaça arredondada.",
                (
                    Acao("Ver o vídeo do tatu-bola na base",
                         "A câmera registrou o tatu-bola fechando a carapaça e escondendo as partes mais macias do corpo."),
                    Acao("Comparar o início e o fim da gravação",
                         "No mesmo vídeo vi as passadas do tatu-bola, a carapaça fechada e a retomada do caminho.", 2),
                ),
            ),
            Parada(
                "caatinga-mapas", "Duas esquinas do seu mapa agora têm registros muito diferentes. Como deixá-los legíveis?",
                (
                    Acao("Criar uma legenda para o trecho seco",
                         "O relato do tatu-bola ficou ligado ao solo aberto em que a câmera o registrou."),
                    Acao("Organizar lado a lado os registros da mata e do chão seco",
                         "Marquei a mata da nascente para a ave e o trecho aberto para o tatu. Cada observação tem seu lugar.", 1),
                ),
            ),
        ),
    ),
    Rota(
        "Mata Atlântica", "Entre duas copas",
        "Acompanhe um grupo de micos e procure ligações reais entre as copas no mapa.",
        "Da varanda da base, a mata volta a parecer uma faixa contínua. Agora você consegue desenhar onde ela se parte.",
        (
            Parada(
                "copas-chamado", "Na luz da manhã, algo pequeno e alaranjado atravessa os galhos. Vem outro na mesma direção.",
                (
                    Acao("Esboçar a juba no caderno",
                         "Registrei a juba alaranjada dos micos-leões-dourados e o sentido em que o grupo passou."),
                    Acao("Marcar cada pouso observado no mapa",
                         "Os pousos sucessivos desenharam uma rota por galhos próximos no mesmo trecho de mata.", 1),
                ),
            ),
            Parada(
                "copas-oco", "A equipe deixou duas fotos de árvores da borda. Só uma mostra uma cavidade que aparece em vários registros.",
                (
                    Acao("Marcar a árvore com cavidade",
                         "Separei a árvore com oco como ponto de observação. As cavidades podem servir de abrigo aos micos."),
                    Acao("Comparar a chegada e a saída nas gravações",
                         "A câmera mostra micos usando a cavidade ao fim do dia e voltando aos galhos pela manhã.", 2),
                ),
            ),
            Parada(
                "copas-frutos", "Mais dentro da mata, a equipe mostra um vídeo de um muriqui entre folhas e frutos.",
                (
                    Acao("Anotar a alimentação observada",
                         "O vídeo mostra o muriqui manuseando frutos na copa. Guardei o local e o horário."),
                    Acao("Anotar também as árvores usadas no deslocamento",
                         "O vídeo reúne alimentação e deslocamento entre copas. Marquei os ramos usados de apoio durante o percurso.", 1),
                ),
            ),
            Parada(
                "copas-vazio", "No mapa, as copas se aproximam em vários pontos. No mirante, aparece uma abertura larga entre dois fragmentos.",
                (
                    Acao("Distinguir mata contínua e clareira na legenda",
                         "Marquei a abertura. Um caminho desenhado entre duas árvores no papel não garante uma passagem na copa."),
                    Acao("Comparar distâncias a partir de dois mirantes",
                         "Tracei o contorno da abertura e identifiquei o trecho mais curto entre as bordas para estudar uma ligação futura.", 2),
                ),
            ),
            Parada(
                "copas-retorno", "O mapa voltou à base. Agora há espaço para uma proposta de acompanhamento.",
                (
                    Acao("Definir pontos de observação nas bordas",
                         "Sugeri registrar como os micos usam as bordas antes de qualquer mudança no terreno."),
                    Acao("Desenhar um corredor e programar o monitoramento",
                         "O plano liga a recuperação de vegetação ao acompanhamento das passagens do grupo antes e depois da restauração.", 2),
                ),
            ),
        ),
    ),
    Rota(
        "Pantanal", "Onde a água deixou marcas",
        "Compare duas épocas no mesmo mapa, encontre o lugar de pesca do tuiuiú e siga o movimento das ariranhas.",
        "A água volta a ocupar o espaço que só parecia vazio. Você devolve dois mapas, cada um com sua data.",
        (
            Parada(
                "pantanal-regua", "Da régua do porto até a árvore isolada há água rasa. Na foto antiga, aquele mesmo trecho parece um campo.",
                (
                    Acao("Localizar a árvore nas duas fotos",
                         "Usei a mesma árvore para comparar o alcance da água nas duas épocas."),
                    Acao("Cruzar as datas das fotos com a régua do porto",
                         "Organizei a foto de cheia e a de água baixa pelas datas. O limite da água mudou enquanto o ponto de referência ficou fixo.", 1),
                ),
            ),
            Parada(
                "pantanal-bico", "Uma ave de pernas compridas caminha bem devagar no trecho raso. O bico mergulha de repente.",
                (
                    Acao("Marcar a faixa rasa usada pelo tuiuiú",
                         "Posicionei no mapa o ponto em que o tuiuiú procurou alimento caminhando pela água rasa."),
                    Acao("Rever a sequência para identificar a captura",
                         "Nos quadros consecutivos, o bico sai da água com um peixe. A sequência esclarece o que ele fazia naquele ponto.", 2),
                ),
            ),
            Parada(
                "pantanal-vozes", "Do outro lado da curva chegam sons interrompidos. Mais de uma cabeça aparece acima da água.",
                (
                    Acao("Anotar os sons e aguardar no mirante",
                         "O registro tem sons e várias ariranhas vistas juntas da margem."),
                    Acao("Contar os indivíduos numa tomada contínua",
                         "Usei um trecho contínuo para contar quantas ariranhas cruzaram juntas sem repetir as que voltaram ao quadro.", 1),
                ),
            ),
            Parada(
                "pantanal-rotas", "A faixa de bancos rasos e o trecho fundo do rio aparecem próximos no papel. Em campo, cada observação aponta para um lugar.",
                (
                    Acao("Separar os dois tipos de registro no mapa",
                         "Separei a busca do tuiuiú em água rasa da passagem do grupo de ariranhas pelo canal."),
                    Acao("Montar a mesma comparação para a foto de água baixa",
                         "Anotei onde ainda havia bancos rasos e um canal aberto na água baixa. O mapa orienta uma nova visita.", 2),
                ),
            ),
            Parada(
                "pantanal-volta", "Você volta ao porto. A equipe tem espaço para um ponto fixo ou dois pontos em ambientes diferentes.",
                (
                    Acao("Repetir as fotos a partir da régua do porto",
                         "Escolhi um ponto fixo com a mesma direção da foto para acompanhar a altura da água."),
                    Acao("Propor uma dupla de pontos em cada fase da água",
                         "Separei um ponto para a zona rasa e outro para o canal, para repetir as observações em ambas as fases.", 2),
                ),
            ),
        ),
    ),
    Rota(
        "Pampa", "O campo que dá sinais",
        "Escute um quero-quero, encontre um jeito de desviar do ninho e descubra quem cruzou a trilha ao entardecer.",
        "O portão da base fecha sem pressa. Você guardou um caminho para as pessoas e deixou espaço para os bichos.",
        (
            Parada(
                "pampa-alarme", "Um quero-quero chama e repete a passagem baixa perto de um trecho de gramado aberto.",
                (
                    Acao("Marcar de longe o setor dos voos",
                         "Registrei o setor em que se repetiram os voos e mantive a equipe no caminho já aberto."),
                    Acao("Usar o binóculo do mirante para revisar o chão",
                         "Do mirante, distingui a ave junto de um ninho no solo. A equipe pôde desviar sem pisar no setor.", 2),
                ),
            ),
            Parada(
                "pampa-desvio", "A linha mais curta da trilha passa pelo meio do setor da ave. Uma volta maior segue pelas marcas antigas do caminho.",
                (
                    Acao("Indicar o caminho antigo na placa",
                         "O desvio usa um caminho aberto e mantém as pessoas fora do setor observado."),
                    Acao("Checar de longe os pontos de entrada e saída",
                         "Revisei até onde vai o desvio. Os pontos marcados ajudam a evitar que alguém volte cedo demais ao trecho da ave.", 1),
                ),
            ),
            Parada(
                "pampa-sombra", "Já perto do fim da tarde, a câmera flagra um canídeo baixo cruzando o campo na direção de uma borda de arbustos.",
                (
                    Acao("Desenhar a trajetória registrada",
                         "Tracei o caminho do graxaim-do-campo entre a área aberta e os arbustos."),
                    Acao("Rever o vídeo para situar onde ele parou",
                         "O graxaim cruzou o campo e parou na vegetação da borda. Separei deslocamento e parada no caderno.", 2),
                ),
            ),
            Parada(
                "pampa-borda", "As fotos da trilha foram tiradas em dois pontos. Um mostra campo aberto. O outro mostra a transição para arbustos.",
                (
                    Acao("Associar cada foto ao ponto de câmera",
                         "Guardei cada foto com sua posição. Assim, travessia em campo aberto e atividade na borda ficam legíveis."),
                    Acao("Comparar os registros feitos em horários parecidos",
                         "Escolhi fotos do mesmo horário em cada ponto para comparar o uso do campo e da borda.", 1),
                ),
            ),
            Parada(
                "pampa-volta", "A equipe precisa escrever um recado a quem vai abrir o portão amanhã.",
                (
                    Acao("Descrever onde fica o desvio da ave",
                         "Deixei o caminho desenhado e o setor do ninho marcado para a próxima visita."),
                    Acao("Acrescentar os pontos das câmeras e o horário dos registros",
                         "Meu relatório reúne o caminho do público e os pontos que merecem nova observação ao entardecer.", 2),
                ),
            ),
        ),
    ),
)
