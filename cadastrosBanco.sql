-- =========================================
-- NOVOS BIOMAS (IDs 2 a 6)
-- =========================================
INSERT INTO Bioma (nome, descricao) VALUES
('Cerrado', 'Savana mais rica em biodiversidade do mundo, localizada no Brasil Central'),
('Mata Atlântica', 'Floresta tropical costeira com altíssimo índice de endemismo'),
('Caatinga', 'Bioma exclusivamente brasileiro com clima semiárido e vegetação adaptada à seca'),
('Pantanal', 'Maior planície alagável contínua do planeta'),
('Pampa', 'Campos sulinos marcados por vastas planícies e clima subtropical');

-- =========================================
-- NOVOS ANIMAIS (IDs 2 a 12 - 2 por bioma)
-- =========================================
INSERT INTO Animal (nome, nome_cientifico, descricao, id_bioma) VALUES
-- Amazônia (id_bioma = 1, já tem a Onça-pintada como id 1)
('Boto-cor-de-rosa', 'Inia geoffrensis', 'Maior golfinho de água doce do mundo, símbolo do folclore amazônico', 1),

-- Cerrado (id_bioma = 2)
('Lobo-guará', 'Chrysocyon brachyurus', 'Maior canídeo da América do Sul, conhecido pelas longas pernas', 2),
('Tamanduá-bandeira', 'Myrmecophaga tridactyla', 'Mamífero insetívoro desdentado com focinho alongado e cauda peluda', 2),

-- Mata Atlântica (id_bioma = 3)
('Mico-leão-dourado', 'Leontopithecus rosalia', 'Pequeno primata de pelagem alaranjada endêmico do estado do Rio de Janeiro', 3),
('Muriqui-do-norte', 'Brachyteles hypoxanthus', 'Maior primata das Américas, também conhecido como mono-carvoeiro', 3),

-- Caatinga (id_bioma = 4)
('Tatu-bola', 'Tolypeutes tricinctus', 'Única espécie de tatu capaz de se fechar totalmente em forma de bola', 4),
('Soldadinho-do-araripe', 'Antilophia bokermanni', 'Ave criticamente ameaçada encontrada apenas na Chapada do Araripe, no Ceará', 4),

-- Pantanal (id_bioma = 5)
('Tuiuiú', 'Jabiru mycteria', 'Ave símbolo do Pantanal, famosa por seu porte gigante e pescoço preto e vermelho', 5),
('Ariranha', 'Pteronura brasiliensis', 'Mamífero semiaquático carnívoro que vive em grupos familiares barulhentos', 5),

-- Pampa (id_bioma = 6)
('Quero-quero', 'Vanellus chilensis', 'Ave territorialista muito comum nos campos do sul do Brasil', 6),
('Graxaim-do-campo', 'Lycalopex gymnocercus', 'Canídeo silvestre onívoro adaptado às áreas abertas do sul', 6);

-- =========================================
-- PERGUNTAS DOS NOVOS ANIMAIS
-- =========================================
INSERT INTO Perguntas
(enunciado, alternativa_a, alternativa_b, alternativa_c, alternativa_d, resposta, pontuacao, dificuldade, id_animal)
VALUES

-- 2. Boto-cor-de-rosa (id_animal = 2)
('Qual é o habitat natural do boto-cor-de-rosa?', 'Recifes de coral no oceano', 'Rios de água doce da bacia Amazônica', 'Lagoas salgadas do litoral', 'Riachos congelados dos Andes', 'B', 10, 'Facil', 2),
('Qual característica física ajuda o boto-cor-de-rosa a navegar em rios turvos e florestas alagadas?', 'Visão noturna infravermelha', 'Ecolocalização e pescoço flexível', 'Antenas sensoriais na cauda', 'Guelras para respirar debaixo d''água', 'B', 20, 'Medio', 2),
('O que influencia a intensidade da cor rosada nos botos-cor-de-rosa adultos?', 'Apenas a temperatura da água', 'Idade, sexo, atividade física e exposição ao sol', 'O consumo exclusivo de algas vermelhas', 'A profundidade em que costumam dormir', 'B', 30, 'Dificil', 2),

-- 3. Lobo-guará (id_animal = 3)
('Qual é a principal característica física que diferencia o lobo-guará de outros canídeos?', 'Suas orelhas extremamente curtas', 'Suas pernas muito longas e finas', 'Sua cauda totalmente sem pelos', 'Suas listras pretas pelo corpo', 'B', 10, 'Facil', 3),
('Qual fruto típico do Cerrado representa grande parte da dieta do lobo-guará?', 'Açaí', 'Caju', 'Lobeira', 'Guaraná', 'C', 20, 'Medio', 3),
('Qual é o papel ecológico do lobo-guará ao se alimentar da fruta-do-lobo?', 'Eliminar pragas que atacam as raízes', 'Atuar como importante dispersor de sementes pelo Cerrado', 'Polinizar as flores noturnas da planta', 'Impedir o crescimento de outras árvores', 'B', 30, 'Dificil', 3),

-- 4. Tamanduá-bandeira (id_animal = 4)
('Do que se alimenta principalmente o tamanduá-bandeira?', 'Frutas e raízes', 'Pequenos peixes e anfíbios', 'Formigas e cupins', 'Folhas de eucalipto', 'C', 10, 'Facil', 4),
('Como o tamanduá-bandeira captura seu alimento sem possuir dentes?', 'Engolindo pedras para triturar a comida', 'Usando uma língua longa, pegajosa e rápida', 'Dissolvendo as presas fora do corpo', 'Usando o bico afiado para cortar', 'B', 20, 'Medio', 4),
('Por que o tamanduá-bandeira caminha apoiando os nós dos dedos no chão?', 'Para fazer menos barulho na floresta', 'Para proteger suas enormes garras dianteiras do desgaste', 'Porque não possui ossos nas patas', 'Para conseguir nadar mais rápido', 'B', 30, 'Dificil', 4),

-- 5. Mico-leão-dourado (id_animal = 5)
('Em qual bioma brasileiro vive naturalmente o mico-leão-dourado?', 'Pantanal', 'Caatinga', 'Mata Atlântica', 'Pampa', 'C', 10, 'Facil', 5),
('Quais são os hábitos de atividade do mico-leão-dourado?', 'Estritamente noturnos', 'Diurnos, dormindo em ocos de árvores à noite', 'Subterrâneos durante o verão', 'Aquáticos na maior parte do dia', 'B', 20, 'Medio', 5),
('Qual fator histórico quase levou o mico-leão-dourado à extinção na década de 1970?', 'Caça para alimentação humana', 'Desmatamento severo e tráfico ilegal de animais silvestres', 'Competição direta com lobos-guarás', 'Mudanças climáticas na região sul', 'B', 30, 'Dificil', 5),

-- 6. Muriqui-do-norte (id_animal = 6)
('O muriqui-do-norte detém qual título entre os primatas das Américas?', 'O menor primata do continente', 'O maior primata das Américas', 'O único primata que vive no deserto', 'O primata mais veloz em terra firme', 'B', 10, 'Facil', 6),
('Qual é a base da alimentação do muriqui-do-norte?', 'Pequenos répteis e aves', 'Folhas, frutos e flores', 'Insetos aquáticos', 'Peixes de rios rasos', 'B', 20, 'Medio', 6),
('Qual comportamento social chama a atenção dos pesquisadores no muriqui-do-norte?', 'Agressividade extrema entre machos', 'Sociedade pacífica e igualitária, sem disputas violentas', 'Vida totalmente solitária desde o nascimento', 'Formação de colmeias subterrâneas', 'B', 30, 'Dificil', 6),

-- 7. Tatu-bola (id_animal = 7)
('Qual é a principal defesa do tatu-bola quando se sente ameaçado?', 'Soltar um odor forte como o gambá', 'Enrolar-se completamente formando uma esfera blindada', 'Subir rapidamente até o topo das árvores', 'Cavar túneis embaixo d''água', 'B', 10, 'Facil', 7),
('O tatu-bola é um animal endêmico de qual país?', 'Argentina', 'Brasil', 'Colômbia', 'Peru', 'B', 20, 'Medio', 7),
('Por que a estratégia de defesa do tatu-bola falha contra caçadores humanos?', 'Porque ele fica visível no escuro', 'Porque ao fechar-se em bola, ele não foge e pode ser facilmente apanhado', 'Porque sua carapaça é muito macia', 'Porque ele emite um som alto quando se fecha', 'B', 30, 'Dificil', 7),

-- 8. Soldadinho-do-araripe (id_animal = 8)
('Em qual estado brasileiro o soldadinho-do-araripe é encontrado exclusivamente?', 'Amazonas', 'Ceará', 'Rio Grande do Sul', 'Mato Grosso', 'B', 10, 'Facil', 8),
('Como diferenciar o macho adulto da fêmea do soldadinho-do-araripe?', 'O macho é maior e totalmente preto', 'O macho tem plumagem branca com topete vermelho, enquanto a fêmea é esverdeada', 'A fêmea possui penas azuis brilhantes', 'Não há diferença visual entre eles', 'B', 20, 'Medio', 8),
('Qual característica ambiental é essencial para a sobrevivência do soldadinho-do-araripe?', 'Dunas de areia seca sem vegetação', 'Matas úmidas próximas às nascentes de água da Chapada do Araripe', 'Campos abertos com neve no inverno', 'Manguezais de água salgada', 'B', 30, 'Dificil', 8),

-- 9. Tuiuiú (id_animal = 9)
('O tuiuiú é a ave símbolo de qual bioma brasileiro?', 'Caatinga', 'Pantanal', 'Pampa', 'Mata Atlântica', 'B', 10, 'Facil', 9),
('De que se alimenta principalmente o tuiuiú nas áreas alagadas?', 'Sementes e castanhas', 'Peixes, moluscos, répteis e pequenos anfíbios', 'Néctar de flores aquáticas', 'Apenas folhas de aguapé', 'B', 20, 'Medio', 9),
('Qual característica torna o ninho do tuiuiú notável na natureza?', 'É construído debaixo da terra', 'É gigante, feito de galhos no topo de árvores altas e reutilizado por anos', 'É feito inteiramente de barro no chão', 'Flutua livremente no meio dos rios', 'B', 30, 'Dificil', 9),

-- 10. Ariranha (id_animal = 10)
('A ariranha é um mamífero parente próximo de qual animal?', 'Capivara', 'Lontra', 'Tamanduá', 'Boto', 'B', 10, 'Facil', 10),
('Como as ariranhas costumam caçar e viver nos rios?', 'De forma totalmente solitária e silenciosa', 'Em grupos familiares cooperativos e muito barulhentos', 'Apenas em terra firme longe da água', 'Parasitando peixes maiores', 'B', 20, 'Medio', 10),
('Qual adaptação física facilita a natação da ariranha?', 'Barbatanas dorsais rígidas', 'Membranas entre os dedos e cauda longa e achatada', 'Casco hidrodinâmico nas costas', 'Guelras laterais no pescoço', 'B', 30, 'Dificil', 10),

-- 11. Quero-quero (id_animal = 11)
('Onde o quero-quero costuma construir seus ninhos?', 'No topo das árvores mais altas', 'Diretamente no chão, em campos abertos e gramados', 'Dentro de cavernas escuras', 'Em fendas de penhascos no mar', 'B', 10, 'Facil', 11),
('Qual recurso físico o quero-quero utiliza para intimidar e afastar intrusos de seu ninho?', 'Esporões ósseos localizados nas asas', 'Garras venenosas nos pés', 'Jatos de tinta escura', 'Mordidas com dentes serrilhados', 'A', 20, 'Medio', 11),
('Qual comportamento curioso o quero-quero utiliza para despistar predadores longe de seus filhotes?', 'Finge estar com a asa quebrada para atrair o predador para longe do ninho', 'Enterra os ovos na areia e abandona o local', 'Imita o rugido de grandes felinos', 'Voa apenas durante eclipses', 'A', 30, 'Dificil', 11),

-- 12. Graxaim-do-campo (id_animal = 12)
('Em qual bioma do sul do Brasil o graxaim-do-campo é típico?', 'Amazônia', 'Pampa', 'Caatinga', 'Pantanal', 'B', 10, 'Facil', 12),
('Como é classificada a alimentação do graxaim-do-campo?', 'Estritamente herbívora', 'Onívora, incluindo frutas, insetos, roedores e aves', 'Exclusivamente insetívora', 'Apenas carniceira', 'B', 20, 'Medio', 12),
('Qual comportamento defensivo o graxaim-do-campo pode adotar ao ser capturado ou acuado?', 'Mudar a cor do pelo para verde', 'Fingir-se de morto (tanatose) até o predador se distrair', 'Soltar espinhos como um porco-espinho', 'Escalar paredes verticais de pedra', 'B', 30, 'Dificil', 12);
