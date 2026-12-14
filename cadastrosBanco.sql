-- Carga dos demais animais e biomas.
-- Os nomes e códigos da carga resolvem as chaves. Execute após schema.sql.

DROP TEMPORARY TABLE IF EXISTS carga_pergunta;
CREATE TEMPORARY TABLE carga_pergunta (
    codigo VARCHAR(80) PRIMARY KEY,
    cientifico VARCHAR(100) NOT NULL,
    enunciado TEXT NOT NULL,
    pontuacao INT NOT NULL,
    dificuldade VARCHAR(8) NOT NULL,
    correta TINYINT UNSIGNED NOT NULL,
    a VARCHAR(255) NOT NULL,
    b VARCHAR(255) NOT NULL,
    c VARCHAR(255) NOT NULL,
    d VARCHAR(255) NOT NULL,
    explicacao TEXT NOT NULL
) DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

INSERT INTO carga_pergunta VALUES
    ('inia-geoffrensis-01', 'Inia geoffrensis', 'Qual é o habitat natural do boto-cor-de-rosa?', 10, 'Facil', 2, 'Recifes de coral no oceano', 'Rios de água doce da bacia Amazônica', 'Lagoas salgadas do litoral', 'Riachos congelados dos Andes', 'O boto vive em água doce. Os rios e as áreas de floresta inundada fazem parte de seu ambiente.'),
    ('inia-geoffrensis-02@2', 'Inia geoffrensis', 'Qual característica física ajuda o boto-cor-de-rosa a navegar em rios turvos e florestas alagadas?', 20, 'Medio', 2, 'Orientação pelo brilho das escamas', 'Ecolocalização e pescoço móvel', 'Percepção de calor pelas nadadeiras', 'Vibrações detectadas pela linha lateral', 'O eco dos sons ajuda o boto a localizar obstáculos em água turva. O pescoço móvel facilita as manobras.'),
    ('inia-geoffrensis-03@2', 'Inia geoffrensis', 'O que influencia a intensidade da cor rosada nos botos-cor-de-rosa adultos?', 30, 'Dificil', 2, 'A salinidade do rio e a cor do sedimento', 'O sexo e as cicatrizes acumuladas na pele', 'O tipo de peixe capturado durante a cheia', 'A profundidade e a iluminação do remanso', 'Os machos adultos tendem a ser mais rosados. As marcas que ficam na pele após a cicatrização contribuem para essa diferença.'),
    ('chrysocyon-brachyurus-01', 'Chrysocyon brachyurus', 'Qual é a principal característica física que diferencia o lobo-guará de outros canídeos?', 10, 'Facil', 2, 'Suas orelhas extremamente curtas', 'Suas pernas muito longas e finas', 'Sua cauda totalmente sem pelos', 'Suas listras pretas pelo corpo', 'As pernas compridas deixam a silhueta do lobo-guará bem diferente da de outros canídeos dos campos.'),
    ('chrysocyon-brachyurus-02', 'Chrysocyon brachyurus', 'Qual fruto típico do Cerrado representa grande parte da dieta do lobo-guará?', 20, 'Medio', 3, 'Açaí', 'Caju', 'Lobeira', 'Guaraná', 'A lobeira produz a fruta-do-lobo, um dos frutos que aparecem com frequência na alimentação da espécie.'),
    ('chrysocyon-brachyurus-03@2', 'Chrysocyon brachyurus', 'Qual é o papel ecológico do lobo-guará ao se alimentar da fruta-do-lobo?', 30, 'Dificil', 2, 'Transportar pólen entre flores da lobeira', 'Dispersar sementes ao longo de seus trajetos', 'Abrir os frutos para que a planta libere pólen', 'Remover as sementes antes que amadureçam', 'O lobo-guará come o fruto e pode eliminar as sementes longe da planta de origem.'),
    ('myrmecophaga-tridactyla-01', 'Myrmecophaga tridactyla', 'Do que se alimenta principalmente o tamanduá-bandeira?', 10, 'Facil', 3, 'Frutas e raízes', 'Pequenos peixes e anfíbios', 'Formigas e cupins', 'Folhas de eucalipto', 'Formigas e cupins vivem em colônias. O tamanduá abre ninhos com as garras para alcançar esses insetos.'),
    ('myrmecophaga-tridactyla-02@2', 'Myrmecophaga tridactyla', 'Como o tamanduá-bandeira captura seu alimento sem possuir dentes?', 20, 'Medio', 2, 'Aspira as presas com o focinho', 'Recolhe insetos com a língua pegajosa', 'Filtra a terra pelas bordas dos lábios', 'Prende os insetos com as patas dianteiras', 'Os insetos aderem à língua coberta de saliva e são recolhidos para a boca.'),
    ('myrmecophaga-tridactyla-03@2', 'Myrmecophaga tridactyla', 'Por que o tamanduá-bandeira caminha apoiando os nós dos dedos no chão?', 30, 'Dificil', 2, 'Aumentar a aderência das patas em solo úmido', 'Evitar o desgaste das garras dianteiras', 'Ampliar a área de contato em terrenos macios', 'Reduzir as vibrações ao se aproximar da presa', 'Ao dobrar as garras para caminhar, o tamanduá preserva as pontas que usa para abrir formigueiros e cupinzeiros.'),
    ('leontopithecus-rosalia-01', 'Leontopithecus rosalia', 'Em qual bioma brasileiro vive naturalmente o mico-leão-dourado?', 10, 'Facil', 3, 'Pantanal', 'Caatinga', 'Mata Atlântica', 'Pampa', 'A distribuição natural do mico-leão-dourado está ligada às florestas de Mata Atlântica do Rio de Janeiro.'),
    ('leontopithecus-rosalia-02@2', 'Leontopithecus rosalia', 'Quais são os hábitos de atividade do mico-leão-dourado?', 20, 'Medio', 2, 'Sai ao anoitecer e repousa ao amanhecer', 'Busca alimento de dia e dorme à noite', 'Forrageia à noite e se abriga durante o dia', 'Concentra a atividade nas horas de penumbra', 'Ele procura alimento durante o dia e costuma usar cavidades de árvores para dormir.'),
    ('leontopithecus-rosalia-03@2', 'Leontopithecus rosalia', 'Qual fator histórico quase levou o mico-leão-dourado à extinção na década de 1970?', 30, 'Dificil', 2, 'Secas prolongadas e competição por abrigos', 'Perda de floresta e captura para comércio', 'Escassez de frutos e cheias prolongadas', 'Competição por alimento e perda de polinizadores', 'A derrubada da mata reduziu o habitat, enquanto a captura retirou indivíduos dos grupos que restavam.'),
    ('brachyteles-hypoxanthus-01@2', 'Brachyteles hypoxanthus', 'O muriqui-do-norte detém qual título entre os primatas das Américas?', 10, 'Facil', 2, 'O menor primata das Américas', 'O maior primata das Américas', 'O primata de cauda mais curta das Américas', 'O primata de orelhas maiores das Américas', 'O muriqui-do-norte se destaca pelo grande porte entre os primatas das Américas.'),
    ('brachyteles-hypoxanthus-02', 'Brachyteles hypoxanthus', 'Qual é a base da alimentação do muriqui-do-norte?', 20, 'Medio', 2, 'Pequenos répteis e aves', 'Folhas, frutos e flores', 'Insetos aquáticos', 'Peixes de rios rasos', 'Folhas e partes reprodutivas das plantas, como flores e frutos, compõem a base de sua dieta.'),
    ('brachyteles-hypoxanthus-03@2', 'Brachyteles hypoxanthus', 'Qual comportamento social chama a atenção dos pesquisadores no muriqui-do-norte?', 30, 'Dificil', 2, 'Defesa de territórios individuais pelos machos', 'Convívio com pouca agressão entre os machos', 'Hierarquia mantida por disputas entre machos', 'Expulsão dos machos jovens pelo líder do bando', 'Pesquisadores descrevem poucas agressões entre os machos e pouca evidência de uma hierarquia rígida entre eles.'),
    ('tolypeutes-tricinctus-01@2', 'Tolypeutes tricinctus', 'Qual é a principal defesa do tatu-bola quando se sente ameaçado?', 10, 'Facil', 2, 'Refugiar-se em uma toca profunda', 'Enrolar o corpo em uma bola', 'Encostar o ventre num tronco', 'Enterrar a cabeça no solo', 'Ao se enrolar, o tatu-bola aproxima as partes da carapaça e protege o ventre.'),
    ('tolypeutes-tricinctus-02', 'Tolypeutes tricinctus', 'O tatu-bola é um animal endêmico de qual país?', 20, 'Medio', 2, 'Argentina', 'Brasil', 'Colômbia', 'Peru', 'A distribuição natural de Tolypeutes tricinctus é restrita ao Brasil. É esse o sentido de espécie endêmica.'),
    ('tolypeutes-tricinctus-03@2', 'Tolypeutes tricinctus', 'Por que a estratégia de defesa do tatu-bola falha contra caçadores humanos?', 30, 'Dificil', 2, 'A carapaça deixa o ventre exposto ao se fechar', 'Ao se enrolar, ele permanece imóvel e acessível', 'O contato das placas produz um som de alerta', 'Ao fechar a cauda, ele deixa a cabeça exposta', 'A carapaça fechada protege as partes moles, mas o animal fica parado e pode ser recolhido inteiro.'),
    ('antilophia-bokermanni-01', 'Antilophia bokermanni', 'Em qual estado brasileiro o soldadinho-do-araripe é encontrado exclusivamente?', 10, 'Facil', 2, 'Amazonas', 'Ceará', 'Rio Grande do Sul', 'Mato Grosso', 'As áreas conhecidas da espécie ficam na encosta da Chapada do Araripe, no sul do Ceará.'),
    ('antilophia-bokermanni-02@2', 'Antilophia bokermanni', 'Como diferenciar o macho adulto da fêmea do soldadinho-do-araripe?', 20, 'Medio', 2, 'Macho e fêmea com topetes azuis', 'Macho branco de topete vermelho e fêmea verde', 'Macho verde e fêmea branca de topete vermelho', 'Macho e fêmea verdes com cauda vermelha', 'A diferença de plumagem entre os sexos é visível. O macho adulto tem topete vermelho e a fêmea apresenta tons esverdeados.'),
    ('antilophia-bokermanni-03@2', 'Antilophia bokermanni', 'Qual característica ambiental é essencial para a sobrevivência do soldadinho-do-araripe?', 30, 'Dificil', 2, 'Matas secas de encosta com chuvas passageiras', 'Matas úmidas alimentadas por nascentes', 'Campos de altitude com vegetação rasteira', 'Várzeas abertas inundadas na época das chuvas', 'As nascentes sustentam trechos de mata úmida na encosta da chapada. É nessa vegetação que a ave encontra locais de reprodução.'),
    ('jabiru-mycteria-01', 'Jabiru mycteria', 'O tuiuiú é a ave símbolo de qual bioma brasileiro?', 10, 'Facil', 2, 'Caatinga', 'Pantanal', 'Pampa', 'Mata Atlântica', 'O tuiuiú é associado ao Pantanal como ave símbolo. Isso não limita sua ocorrência a esse bioma.'),
    ('jabiru-mycteria-02@2', 'Jabiru mycteria', 'De que se alimenta principalmente o tuiuiú nas áreas alagadas?', 20, 'Medio', 2, 'Frutos caídos e sementes de gramíneas', 'Peixes e outros animais aquáticos', 'Brotos de plantas aquáticas e raízes', 'Pólen e néctar das flores ribeirinhas', 'Ao caminhar em águas rasas, o tuiuiú captura peixes e outros pequenos animais aquáticos.'),
    ('jabiru-mycteria-03@2', 'Jabiru mycteria', 'Qual característica torna o ninho do tuiuiú notável na natureza?', 30, 'Dificil', 2, 'Taça de barro presa à forquilha de uma árvore', 'Plataforma de galhos reutilizada por anos', 'Cesto de fibras pendente sobre áreas alagadas', 'Cavidade em tronco escavada a cada postura', 'O casal pode acrescentar galhos a uma plataforma usada em temporadas anteriores. Isso ajuda a explicar o tamanho de alguns ninhos.'),
    ('pteronura-brasiliensis-01', 'Pteronura brasiliensis', 'A ariranha é um mamífero parente próximo de qual animal?', 10, 'Facil', 2, 'Capivara', 'Lontra', 'Tamanduá', 'Boto', 'Ariranhas e lontras pertencem à família dos mustelídeos. A semelhança vai além do hábito de nadar.'),
    ('pteronura-brasiliensis-02@2', 'Pteronura brasiliensis', 'Como as ariranhas costumam caçar e viver nos rios?', 20, 'Medio', 2, 'Em pares que se separam para pescar', 'Em grupos familiares que cooperam', 'Em bandos formados só por filhotes', 'Em territórios individuais de pesca', 'Os membros do grupo familiar se comunicam por vocalizações e podem cooperar durante a pesca.'),
    ('pteronura-brasiliensis-03@2', 'Pteronura brasiliensis', 'Qual adaptação física facilita a natação da ariranha?', 30, 'Dificil', 2, 'Patas traseiras em forma de remo e cauda curta', 'Dedos com membranas e cauda achatada', 'Dedos alongados com lobos laterais separados', 'Patas dianteiras em forma de nadadeiras', 'As membranas aumentam a superfície das patas que empurra a água. A cauda também participa da propulsão.'),
    ('vanellus-chilensis-01@2', 'Vanellus chilensis', 'Onde o quero-quero costuma construir seus ninhos?', 10, 'Facil', 2, 'Em forquilhas de árvores ribeirinhas', 'No solo, em áreas abertas', 'Em cavidades de troncos secos', 'Em ninhos suspensos na vegetação', 'O quero-quero põe os ovos no solo. Por isso um adulto pode defender um trecho de gramado mesmo sem haver árvore por perto.'),
    ('vanellus-chilensis-02@2', 'Vanellus chilensis', 'Qual recurso físico o quero-quero utiliza para intimidar e afastar intrusos de seu ninho?', 20, 'Medio', 1, 'Esporões nas asas', 'Esporões nos calcanhares', 'Garras curvas nas asas', 'Cristas ósseas no bico', 'Os esporões ficam nas asas. Ao fazer voos de defesa, a ave pode exibi-los ou atingir um intruso com eles.'),
    ('vanellus-chilensis-03@2', 'Vanellus chilensis', 'Qual comportamento curioso o quero-quero utiliza para despistar predadores longe de seus filhotes?', 30, 'Dificil', 1, 'Simula uma lesão na asa e se afasta do ninho', 'Carrega os filhotes para outro ponto do campo', 'Recobre os filhotes com folhas enquanto vocaliza', 'Transfere os ovos para perto de outra ninhada', 'Ao simular uma lesão e se afastar, o adulto pode desviar a atenção do predador dos filhotes.'),
    ('lycalopex-gymnocercus-01', 'Lycalopex gymnocercus', 'Em qual bioma do sul do Brasil o graxaim-do-campo é típico?', 10, 'Facil', 2, 'Amazônia', 'Pampa', 'Caatinga', 'Pantanal', 'Os campos abertos do sul do Brasil fazem parte do Pampa e estão entre os ambientes ocupados pelo graxaim-do-campo.'),
    ('lycalopex-gymnocercus-02@2', 'Lycalopex gymnocercus', 'Como é classificada a alimentação do graxaim-do-campo?', 20, 'Medio', 2, 'Herbívora, baseada em folhas e brotos', 'Onívora, com frutos e pequenas presas', 'Insetívora, baseada em larvas e cupins', 'Piscívora, com peixes de águas rasas', 'A alimentação inclui itens de origem vegetal e animal. Essa combinação caracteriza a onivoria.'),
    ('lycalopex-gymnocercus-03@2', 'Lycalopex gymnocercus', 'Qual comportamento defensivo o graxaim-do-campo pode adotar ao ser capturado ou acuado?', 30, 'Dificil', 2, 'Erguer a cauda e liberar um jato de secreção', 'Ficar imóvel como se estivesse morto', 'Encolher o corpo e eriçar espinhos dorsais', 'Bater as patas traseiras contra o solo em série', 'A imobilidade defensiva recebe o nome de tanatose. O animal parece morto durante o episódio.');

START TRANSACTION;

INSERT INTO bioma (nome, descricao) VALUES
    ('Amazônia', 'Maior bioma brasileiro'),
    ('Cerrado', 'Savana mais rica em biodiversidade do mundo, localizada no Brasil Central'),
    ('Mata Atlântica', 'Floresta tropical costeira com altíssimo índice de endemismo'),
    ('Caatinga', 'Bioma exclusivamente brasileiro com clima semiárido e vegetação adaptada à seca'),
    ('Pantanal', 'Maior planície alagável contínua do planeta'),
    ('Pampa', 'Campos sulinos marcados por vastas planícies e clima subtropical')
ON DUPLICATE KEY UPDATE id = id;

INSERT INTO animal (nome, nome_cientifico, descricao) VALUES
    ('Boto-cor-de-rosa', 'Inia geoffrensis', 'Maior golfinho de água doce do mundo, símbolo do folclore amazônico'),
    ('Lobo-guará', 'Chrysocyon brachyurus', 'Maior canídeo da América do Sul, conhecido pelas longas pernas'),
    ('Tamanduá-bandeira', 'Myrmecophaga tridactyla', 'Mamífero insetívoro desdentado com focinho alongado e cauda peluda'),
    ('Mico-leão-dourado', 'Leontopithecus rosalia', 'Pequeno primata de pelagem alaranjada endêmico do estado do Rio de Janeiro'),
    ('Muriqui-do-norte', 'Brachyteles hypoxanthus', 'Maior primata das Américas, também conhecido como mono-carvoeiro'),
    ('Tatu-bola', 'Tolypeutes tricinctus', 'Única espécie de tatu capaz de se fechar totalmente em forma de bola'),
    ('Soldadinho-do-araripe', 'Antilophia bokermanni', 'Ave criticamente ameaçada encontrada apenas na Chapada do Araripe, no Ceará'),
    ('Tuiuiú', 'Jabiru mycteria', 'Ave símbolo do Pantanal, famosa por seu porte gigante e pescoço preto e vermelho'),
    ('Ariranha', 'Pteronura brasiliensis', 'Mamífero semiaquático carnívoro que vive em grupos familiares barulhentos'),
    ('Quero-quero', 'Vanellus chilensis', 'Ave territorialista muito comum nos campos do sul do Brasil'),
    ('Graxaim-do-campo', 'Lycalopex gymnocercus', 'Canídeo silvestre onívoro adaptado às áreas abertas do sul')
ON DUPLICATE KEY UPDATE id = id;

INSERT INTO animal_bioma (id_animal, id_bioma)
SELECT a.id, b.id FROM (
    SELECT 'Inia geoffrensis' AS cientifico, 'Amazônia' AS bioma
    UNION ALL SELECT 'Chrysocyon brachyurus' AS cientifico, 'Cerrado' AS bioma
    UNION ALL SELECT 'Myrmecophaga tridactyla' AS cientifico, 'Cerrado' AS bioma
    UNION ALL SELECT 'Leontopithecus rosalia' AS cientifico, 'Mata Atlântica' AS bioma
    UNION ALL SELECT 'Brachyteles hypoxanthus' AS cientifico, 'Mata Atlântica' AS bioma
    UNION ALL SELECT 'Tolypeutes tricinctus' AS cientifico, 'Caatinga' AS bioma
    UNION ALL SELECT 'Antilophia bokermanni' AS cientifico, 'Caatinga' AS bioma
    UNION ALL SELECT 'Jabiru mycteria' AS cientifico, 'Pantanal' AS bioma
    UNION ALL SELECT 'Pteronura brasiliensis' AS cientifico, 'Pantanal' AS bioma
    UNION ALL SELECT 'Vanellus chilensis' AS cientifico, 'Pampa' AS bioma
    UNION ALL SELECT 'Lycalopex gymnocercus' AS cientifico, 'Pampa' AS bioma
    UNION ALL SELECT 'Panthera onca' AS cientifico, 'Cerrado' AS bioma
    UNION ALL SELECT 'Panthera onca' AS cientifico, 'Pantanal' AS bioma
) AS vinculo
JOIN animal a ON a.nome_cientifico = vinculo.cientifico
JOIN bioma b ON b.nome = CONVERT(vinculo.bioma USING utf8mb4) COLLATE utf8mb4_0900_as_ci
ON DUPLICATE KEY UPDATE id_animal = animal_bioma.id_animal;

-- Reconhece perguntas já cadastradas antes de receberem o código estável.
UPDATE pergunta p
JOIN animal a ON a.id = p.id_animal
JOIN carga_pergunta c ON c.cientifico = a.nome_cientifico AND BINARY c.enunciado = BINARY p.enunciado
LEFT JOIN pergunta existente ON existente.codigo_carga = SUBSTRING_INDEX(c.codigo, '@', 1)
SET p.codigo_carga = SUBSTRING_INDEX(c.codigo, '@', 1)
WHERE p.codigo_carga IS NULL AND existente.id IS NULL;

INSERT INTO pergunta (codigo_carga, id_animal, enunciado, pontuacao, dificuldade, arquivado_em)
SELECT c.codigo, a.id, c.enunciado, COALESCE(anterior.pontuacao, c.pontuacao),
       COALESCE(anterior.dificuldade, c.dificuldade), anterior.arquivado_em
FROM carga_pergunta c JOIN animal a ON a.nome_cientifico = c.cientifico
LEFT JOIN pergunta anterior ON c.codigo = CONCAT(anterior.codigo_carga, '@2')
ON DUPLICATE KEY UPDATE id = pergunta.id;

INSERT INTO alternativa (id_pergunta, id, texto)
SELECT p.id, opcoes.id, ELT(opcoes.id, c.a, c.b, c.c, c.d)
FROM carga_pergunta c
JOIN pergunta p ON p.codigo_carga = c.codigo
CROSS JOIN (SELECT 1 AS id UNION ALL SELECT 2 UNION ALL SELECT 3 UNION ALL SELECT 4) AS opcoes
WHERE p.id_alternativa_correta IS NULL
ON DUPLICATE KEY UPDATE texto = alternativa.texto;

UPDATE pergunta p JOIN carga_pergunta c ON c.codigo = p.codigo_carga
SET p.id_alternativa_correta = COALESCE(p.id_alternativa_correta, c.correta),
    p.explicacao = COALESCE(p.explicacao, c.explicacao)
WHERE p.id_alternativa_correta IS NULL OR p.explicacao IS NULL;

-- A edição antiga conserva as opções e as tentativas originais.
UPDATE pergunta anterior
JOIN carga_pergunta c ON c.codigo = CONCAT(anterior.codigo_carga, '@2')
JOIN pergunta nova ON nova.codigo_carga = c.codigo
SET anterior.arquivado_em = CURRENT_TIMESTAMP
WHERE anterior.arquivado_em IS NULL AND nova.id_alternativa_correta IS NOT NULL;

-- Paradas do modo expedições. Os códigos correspondem aos roteiros do Python.
INSERT INTO encontro_campo (codigo, id_bioma, id_animal, ordem, titulo)
SELECT e.codigo, b.id, a.id, e.ordem, e.titulo
FROM (
    SELECT 'cerrado-camera' AS codigo, 'Chrysocyon brachyurus' AS especie, 1 AS ordem,
           'Primeira observação' AS titulo, 'Cerrado' AS bioma
    UNION ALL SELECT 'cerrado-sementes', 'Chrysocyon brachyurus', 2, 'O destino das sementes', 'Cerrado'
    UNION ALL SELECT 'cerrado-corredor', 'Panthera onca', 3, 'Duas matas e uma passagem', 'Cerrado'
    UNION ALL SELECT 'cerrado-visita', 'Chrysocyon brachyurus', 4, 'As câmeras da trilha', 'Cerrado'
    UNION ALL SELECT 'cerrado-retorno', 'Panthera onca', 5, 'O mapa fica na base', 'Cerrado'
    UNION ALL SELECT 'tamandua-bandeira', 'Myrmecophaga tridactyla', 6, 'A cauda acima do capim', 'Cerrado'
    UNION ALL SELECT 'tamandua-ninhos', 'Myrmecophaga tridactyla', 7, 'Dois montes de terra', 'Cerrado'
    UNION ALL SELECT 'tamandua-ritmo', 'Myrmecophaga tridactyla', 8, 'Uma refeição em movimento', 'Cerrado'
    UNION ALL SELECT 'tamandua-mapa', 'Myrmecophaga tridactyla', 9, 'O lado em branco do mapa', 'Cerrado'
    UNION ALL SELECT 'tamandua-relatorio', 'Myrmecophaga tridactyla', 10, 'Um campo sem foto', 'Cerrado'
    UNION ALL SELECT 'varzea-marca', 'Inia geoffrensis', 1, 'A marca no tronco', 'Amazônia'
    UNION ALL SELECT 'varzea-respiro', 'Inia geoffrensis', 2, 'Um sopro na curva', 'Amazônia'
    UNION ALL SELECT 'varzea-atalho', 'Inia geoffrensis', 3, 'Caminho entre árvores', 'Amazônia'
    UNION ALL SELECT 'varzea-peixes', 'Inia geoffrensis', 4, 'Peixes na entrada do canal', 'Amazônia'
    UNION ALL SELECT 'varzea-estacoes', 'Inia geoffrensis', 5, 'Dois mapas do mesmo rio', 'Amazônia'
    UNION ALL SELECT 'araripe-caminho', 'Antilophia bokermanni', 1, 'Uma faixa verde na encosta', 'Caatinga'
    UNION ALL SELECT 'araripe-topete', 'Antilophia bokermanni', 2, 'O vermelho entre as folhas', 'Caatinga'
    UNION ALL SELECT 'araripe-agua', 'Antilophia bokermanni', 3, 'Por onde a água passa', 'Caatinga'
    UNION ALL SELECT 'caatinga-escudo', 'Tolypeutes tricinctus', 4, 'Um escudo junto ao chão', 'Caatinga'
    UNION ALL SELECT 'caatinga-mapas', 'Tolypeutes tricinctus', 5, 'Duas paisagens no mapa', 'Caatinga'
    UNION ALL SELECT 'copas-chamado', 'Leontopithecus rosalia', 1, 'Um vulto dourado', 'Mata Atlântica'
    UNION ALL SELECT 'copas-oco', 'Leontopithecus rosalia', 2, 'A árvore da borda', 'Mata Atlântica'
    UNION ALL SELECT 'copas-frutos', 'Brachyteles hypoxanthus', 3, 'Entre ramos e frutos', 'Mata Atlântica'
    UNION ALL SELECT 'copas-vazio', 'Leontopithecus rosalia', 4, 'Onde as copas se separam', 'Mata Atlântica'
    UNION ALL SELECT 'copas-retorno', 'Leontopithecus rosalia', 5, 'Um caminho no papel', 'Mata Atlântica'
    UNION ALL SELECT 'pantanal-regua', 'Jabiru mycteria', 1, 'A régua e a árvore', 'Pantanal'
    UNION ALL SELECT 'pantanal-bico', 'Jabiru mycteria', 2, 'O bico na água', 'Pantanal'
    UNION ALL SELECT 'pantanal-vozes', 'Pteronura brasiliensis', 3, 'Vozes da curva', 'Pantanal'
    UNION ALL SELECT 'pantanal-rotas', 'Pteronura brasiliensis', 4, 'Bancos rasos e canais', 'Pantanal'
    UNION ALL SELECT 'pantanal-volta', 'Jabiru mycteria', 5, 'O porto outra vez', 'Pantanal'
    UNION ALL SELECT 'pampa-alarme', 'Vanellus chilensis', 1, 'O aviso no campo', 'Pampa'
    UNION ALL SELECT 'pampa-desvio', 'Vanellus chilensis', 2, 'O caminho pelo portão', 'Pampa'
    UNION ALL SELECT 'pampa-sombra', 'Lycalopex gymnocercus', 3, 'Vulto de fim de tarde', 'Pampa'
    UNION ALL SELECT 'pampa-borda', 'Lycalopex gymnocercus', 4, 'Entre o campo e os arbustos', 'Pampa'
    UNION ALL SELECT 'pampa-volta', 'Vanellus chilensis', 5, 'Um recado para amanhã', 'Pampa'
) AS e
JOIN bioma b ON b.nome = CONVERT(e.bioma USING utf8mb4) COLLATE utf8mb4_0900_as_ci
JOIN animal a ON a.nome_cientifico = e.especie
ON DUPLICATE KEY UPDATE codigo = encontro_campo.codigo;

COMMIT;
DROP TEMPORARY TABLE carga_pergunta;
