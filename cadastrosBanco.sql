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
    d VARCHAR(255) NOT NULL
) DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

INSERT INTO carga_pergunta VALUES
    ('inia-geoffrensis-01', 'Inia geoffrensis', 'Qual é o habitat natural do boto-cor-de-rosa?', 10, 'Facil', 2, 'Recifes de coral no oceano', 'Rios de água doce da bacia Amazônica', 'Lagoas salgadas do litoral', 'Riachos congelados dos Andes'),
    ('inia-geoffrensis-02', 'Inia geoffrensis', 'Qual característica física ajuda o boto-cor-de-rosa a navegar em rios turvos e florestas alagadas?', 20, 'Medio', 2, 'Visão noturna infravermelha', 'Ecolocalização e pescoço flexível', 'Antenas sensoriais na cauda', 'Guelras para respirar debaixo d''água'),
    ('inia-geoffrensis-03', 'Inia geoffrensis', 'O que influencia a intensidade da cor rosada nos botos-cor-de-rosa adultos?', 30, 'Dificil', 2, 'Apenas a temperatura da água', 'Idade, sexo, atividade física e exposição ao sol', 'O consumo exclusivo de algas vermelhas', 'A profundidade em que costumam dormir'),
    ('chrysocyon-brachyurus-01', 'Chrysocyon brachyurus', 'Qual é a principal característica física que diferencia o lobo-guará de outros canídeos?', 10, 'Facil', 2, 'Suas orelhas extremamente curtas', 'Suas pernas muito longas e finas', 'Sua cauda totalmente sem pelos', 'Suas listras pretas pelo corpo'),
    ('chrysocyon-brachyurus-02', 'Chrysocyon brachyurus', 'Qual fruto típico do Cerrado representa grande parte da dieta do lobo-guará?', 20, 'Medio', 3, 'Açaí', 'Caju', 'Lobeira', 'Guaraná'),
    ('chrysocyon-brachyurus-03', 'Chrysocyon brachyurus', 'Qual é o papel ecológico do lobo-guará ao se alimentar da fruta-do-lobo?', 30, 'Dificil', 2, 'Eliminar pragas que atacam as raízes', 'Atuar como importante dispersor de sementes pelo Cerrado', 'Polinizar as flores noturnas da planta', 'Impedir o crescimento de outras árvores'),
    ('myrmecophaga-tridactyla-01', 'Myrmecophaga tridactyla', 'Do que se alimenta principalmente o tamanduá-bandeira?', 10, 'Facil', 3, 'Frutas e raízes', 'Pequenos peixes e anfíbios', 'Formigas e cupins', 'Folhas de eucalipto'),
    ('myrmecophaga-tridactyla-02', 'Myrmecophaga tridactyla', 'Como o tamanduá-bandeira captura seu alimento sem possuir dentes?', 20, 'Medio', 2, 'Engolindo pedras para triturar a comida', 'Usando uma língua longa, pegajosa e rápida', 'Dissolvendo as presas fora do corpo', 'Usando o bico afiado para cortar'),
    ('myrmecophaga-tridactyla-03', 'Myrmecophaga tridactyla', 'Por que o tamanduá-bandeira caminha apoiando os nós dos dedos no chão?', 30, 'Dificil', 2, 'Para fazer menos barulho na floresta', 'Para proteger suas enormes garras dianteiras do desgaste', 'Porque não possui ossos nas patas', 'Para conseguir nadar mais rápido'),
    ('leontopithecus-rosalia-01', 'Leontopithecus rosalia', 'Em qual bioma brasileiro vive naturalmente o mico-leão-dourado?', 10, 'Facil', 3, 'Pantanal', 'Caatinga', 'Mata Atlântica', 'Pampa'),
    ('leontopithecus-rosalia-02', 'Leontopithecus rosalia', 'Quais são os hábitos de atividade do mico-leão-dourado?', 20, 'Medio', 2, 'Estritamente noturnos', 'Diurnos, dormindo em ocos de árvores à noite', 'Subterrâneos durante o verão', 'Aquáticos na maior parte do dia'),
    ('leontopithecus-rosalia-03', 'Leontopithecus rosalia', 'Qual fator histórico quase levou o mico-leão-dourado à extinção na década de 1970?', 30, 'Dificil', 2, 'Caça para alimentação humana', 'Desmatamento severo e tráfico ilegal de animais silvestres', 'Competição direta com lobos-guarás', 'Mudanças climáticas na região sul'),
    ('brachyteles-hypoxanthus-01', 'Brachyteles hypoxanthus', 'O muriqui-do-norte detém qual título entre os primatas das Américas?', 10, 'Facil', 2, 'O menor primata do continente', 'O maior primata das Américas', 'O único primata que vive no deserto', 'O primata mais veloz em terra firme'),
    ('brachyteles-hypoxanthus-02', 'Brachyteles hypoxanthus', 'Qual é a base da alimentação do muriqui-do-norte?', 20, 'Medio', 2, 'Pequenos répteis e aves', 'Folhas, frutos e flores', 'Insetos aquáticos', 'Peixes de rios rasos'),
    ('brachyteles-hypoxanthus-03', 'Brachyteles hypoxanthus', 'Qual comportamento social chama a atenção dos pesquisadores no muriqui-do-norte?', 30, 'Dificil', 2, 'Agressividade extrema entre machos', 'Sociedade pacífica e igualitária, sem disputas violentas', 'Vida totalmente solitária desde o nascimento', 'Formação de colmeias subterrâneas'),
    ('tolypeutes-tricinctus-01', 'Tolypeutes tricinctus', 'Qual é a principal defesa do tatu-bola quando se sente ameaçado?', 10, 'Facil', 2, 'Soltar um odor forte como o gambá', 'Enrolar-se completamente formando uma esfera blindada', 'Subir rapidamente até o topo das árvores', 'Cavar túneis embaixo d''água'),
    ('tolypeutes-tricinctus-02', 'Tolypeutes tricinctus', 'O tatu-bola é um animal endêmico de qual país?', 20, 'Medio', 2, 'Argentina', 'Brasil', 'Colômbia', 'Peru'),
    ('tolypeutes-tricinctus-03', 'Tolypeutes tricinctus', 'Por que a estratégia de defesa do tatu-bola falha contra caçadores humanos?', 30, 'Dificil', 2, 'Porque ele fica visível no escuro', 'Porque ao fechar-se em bola, ele não foge e pode ser facilmente apanhado', 'Porque sua carapaça é muito macia', 'Porque ele emite um som alto quando se fecha'),
    ('antilophia-bokermanni-01', 'Antilophia bokermanni', 'Em qual estado brasileiro o soldadinho-do-araripe é encontrado exclusivamente?', 10, 'Facil', 2, 'Amazonas', 'Ceará', 'Rio Grande do Sul', 'Mato Grosso'),
    ('antilophia-bokermanni-02', 'Antilophia bokermanni', 'Como diferenciar o macho adulto da fêmea do soldadinho-do-araripe?', 20, 'Medio', 2, 'O macho é maior e totalmente preto', 'O macho tem plumagem branca com topete vermelho, enquanto a fêmea é esverdeada', 'A fêmea possui penas azuis brilhantes', 'Não há diferença visual entre eles'),
    ('antilophia-bokermanni-03', 'Antilophia bokermanni', 'Qual característica ambiental é essencial para a sobrevivência do soldadinho-do-araripe?', 30, 'Dificil', 2, 'Dunas de areia seca sem vegetação', 'Matas úmidas próximas às nascentes de água da Chapada do Araripe', 'Campos abertos com neve no inverno', 'Manguezais de água salgada'),
    ('jabiru-mycteria-01', 'Jabiru mycteria', 'O tuiuiú é a ave símbolo de qual bioma brasileiro?', 10, 'Facil', 2, 'Caatinga', 'Pantanal', 'Pampa', 'Mata Atlântica'),
    ('jabiru-mycteria-02', 'Jabiru mycteria', 'De que se alimenta principalmente o tuiuiú nas áreas alagadas?', 20, 'Medio', 2, 'Sementes e castanhas', 'Peixes, moluscos, répteis e pequenos anfíbios', 'Néctar de flores aquáticas', 'Apenas folhas de aguapé'),
    ('jabiru-mycteria-03', 'Jabiru mycteria', 'Qual característica torna o ninho do tuiuiú notável na natureza?', 30, 'Dificil', 2, 'É construído debaixo da terra', 'É gigante, feito de galhos no topo de árvores altas e reutilizado por anos', 'É feito inteiramente de barro no chão', 'Flutua livremente no meio dos rios'),
    ('pteronura-brasiliensis-01', 'Pteronura brasiliensis', 'A ariranha é um mamífero parente próximo de qual animal?', 10, 'Facil', 2, 'Capivara', 'Lontra', 'Tamanduá', 'Boto'),
    ('pteronura-brasiliensis-02', 'Pteronura brasiliensis', 'Como as ariranhas costumam caçar e viver nos rios?', 20, 'Medio', 2, 'De forma totalmente solitária e silenciosa', 'Em grupos familiares cooperativos e muito barulhentos', 'Apenas em terra firme longe da água', 'Parasitando peixes maiores'),
    ('pteronura-brasiliensis-03', 'Pteronura brasiliensis', 'Qual adaptação física facilita a natação da ariranha?', 30, 'Dificil', 2, 'Barbatanas dorsais rígidas', 'Membranas entre os dedos e cauda longa e achatada', 'Casco hidrodinâmico nas costas', 'Guelras laterais no pescoço'),
    ('vanellus-chilensis-01', 'Vanellus chilensis', 'Onde o quero-quero costuma construir seus ninhos?', 10, 'Facil', 2, 'No topo das árvores mais altas', 'Diretamente no chão, em campos abertos e gramados', 'Dentro de cavernas escuras', 'Em fendas de penhascos no mar'),
    ('vanellus-chilensis-02', 'Vanellus chilensis', 'Qual recurso físico o quero-quero utiliza para intimidar e afastar intrusos de seu ninho?', 20, 'Medio', 1, 'Esporões ósseos localizados nas asas', 'Garras venenosas nos pés', 'Jatos de tinta escura', 'Mordidas com dentes serrilhados'),
    ('vanellus-chilensis-03', 'Vanellus chilensis', 'Qual comportamento curioso o quero-quero utiliza para despistar predadores longe de seus filhotes?', 30, 'Dificil', 1, 'Finge estar com a asa quebrada para atrair o predador para longe do ninho', 'Enterra os ovos na areia e abandona o local', 'Imita o rugido de grandes felinos', 'Voa apenas durante eclipses'),
    ('lycalopex-gymnocercus-01', 'Lycalopex gymnocercus', 'Em qual bioma do sul do Brasil o graxaim-do-campo é típico?', 10, 'Facil', 2, 'Amazônia', 'Pampa', 'Caatinga', 'Pantanal'),
    ('lycalopex-gymnocercus-02', 'Lycalopex gymnocercus', 'Como é classificada a alimentação do graxaim-do-campo?', 20, 'Medio', 2, 'Estritamente herbívora', 'Onívora, incluindo frutas, insetos, roedores e aves', 'Exclusivamente insetívora', 'Apenas carniceira'),
    ('lycalopex-gymnocercus-03', 'Lycalopex gymnocercus', 'Qual comportamento defensivo o graxaim-do-campo pode adotar ao ser capturado ou acuado?', 30, 'Dificil', 2, 'Mudar a cor do pelo para verde', 'Fingir-se de morto (tanatose) até o predador se distrair', 'Soltar espinhos como um porco-espinho', 'Escalar paredes verticais de pedra');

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
LEFT JOIN pergunta existente ON existente.codigo_carga = c.codigo
SET p.codigo_carga = c.codigo
WHERE p.codigo_carga IS NULL AND existente.id IS NULL;

INSERT INTO pergunta (codigo_carga, id_animal, enunciado, pontuacao, dificuldade)
SELECT c.codigo, a.id, c.enunciado, c.pontuacao, c.dificuldade
FROM carga_pergunta c JOIN animal a ON a.nome_cientifico = c.cientifico
ON DUPLICATE KEY UPDATE id = pergunta.id;

INSERT INTO alternativa (id_pergunta, id, texto)
SELECT p.id, opcoes.id, ELT(opcoes.id, c.a, c.b, c.c, c.d)
FROM carga_pergunta c
JOIN pergunta p ON p.codigo_carga = c.codigo
CROSS JOIN (SELECT 1 AS id UNION ALL SELECT 2 UNION ALL SELECT 3 UNION ALL SELECT 4) AS opcoes
WHERE p.id_alternativa_correta IS NULL
ON DUPLICATE KEY UPDATE texto = alternativa.texto;

UPDATE pergunta p JOIN carga_pergunta c ON c.codigo = p.codigo_carga
SET p.id_alternativa_correta = c.correta
WHERE p.id_alternativa_correta IS NULL;

COMMIT;
DROP TEMPORARY TABLE carga_pergunta;
