-- Carga inicial da onça-pintada.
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
    ('panthera-onca-01', 'Panthera onca', 'Qual é o nome científico da onça-pintada?', 10, 'Facil', 1, 'Panthera onca', 'Panthera leo', 'Felis catus', 'Canis lupus', 'O nome científico tem duas partes. Panthera identifica o gênero e onca identifica a espécie dentro dele.'),
    ('panthera-onca-02@2', 'Panthera onca', 'Qual é a principal característica da pelagem da onça-pintada?', 10, 'Facil', 2, 'Listras estreitas e paralelas', 'Manchas em forma de rosetas', 'Pelagem uniforme e acinzentada', 'Faixas largas ao longo do dorso', 'As manchas formam desenhos parecidos com rosas. Esse padrão ajuda a reconhecer a onça, mesmo quando se vê só uma parte da pelagem.'),
    ('panthera-onca-03', 'Panthera onca', 'Em qual continente está localizada a Amazônia?', 10, 'Facil', 3, 'África', 'Europa', 'América do Sul', 'Ásia', 'A floresta amazônica atravessa fronteiras de vários países sul-americanos, entre eles o Brasil.'),
    ('panthera-onca-04', 'Panthera onca', 'A onça-pintada é classificada como qual tipo de animal?', 10, 'Facil', 4, 'Réptil', 'Anfíbio', 'Ave', 'Mamífero', 'Como outros mamíferos, a onça tem pelos e as fêmeas alimentam os filhotes com leite.'),
    ('panthera-onca-05@2', 'Panthera onca', 'Qual é a principal função ecológica da onça-pintada?', 20, 'Medio', 2, 'Polinizar flores de árvores altas', 'Regular as populações de presas', 'Dispersar sementes de frutos carnosos', 'Decompor troncos em áreas úmidas', 'Ao caçar, a onça interfere no tamanho das populações de presas e nas relações entre as espécies.'),
    ('panthera-onca-06@2', 'Panthera onca', 'Qual ambiente pode ser utilizado pela onça-pintada na Amazônia?', 20, 'Medio', 3, 'Estepes frias de alta montanha', 'Dunas costeiras de clima árido', 'Florestas e margens de rios', 'Campos de altitude com geadas', 'Na Amazônia há registros da espécie tanto na floresta quanto nas margens de rios. A água também faz parte do ambiente usado por ela.'),
    ('panthera-onca-07', 'Panthera onca', 'Qual atividade humana representa uma ameaça à sobrevivência da onça-pintada?', 20, 'Medio', 4, 'Preservação de áreas naturais', 'Criação de parques ambientais', 'Recuperação de florestas', 'Desmatamento e perda de habitat', 'O desmatamento reduz as áreas onde a onça encontra abrigo e presas.'),
    ('panthera-onca-08@2', 'Panthera onca', 'Por que a onça-pintada é considerada uma espécie importante para o equilíbrio ecológico?', 30, 'Dificil', 1, 'Regula a abundância de presas pela predação', 'Transporta sementes ao consumir frutos maduros', 'Favorece a polinização ao visitar flores', 'Recicla folhas ao revolver a serapilheira', 'A predação afeta quantas presas sobrevivem. Essa mudança também pode alcançar os organismos dos quais elas se alimentam.'),
    ('panthera-onca-09@2', 'Panthera onca', 'Qual pode ser uma consequência da fragmentação do habitat da onça-pintada?', 30, 'Dificil', 3, 'Maior troca de genes entre os grupos isolados', 'Expansão das áreas contínuas de reprodução', 'Menor fluxo genético entre os fragmentos', 'Maior encontro de parceiros entre reservas', 'Quando a mata vira fragmentos isolados, diminui o encontro entre indivíduos de grupos diferentes e, com ele, a troca de genes.'),
    ('panthera-onca-10@2', 'Panthera onca', 'Qual estratégia contribui para a conservação da onça-pintada em grandes áreas naturais?', 30, 'Dificil', 2, 'Cercar as reservas para conter os deslocamentos', 'Conectar os remanescentes por corredores de mata', 'Concentrar a proteção em pequenas ilhas isoladas', 'Separar as áreas de abrigo das áreas de caça', 'Corredores de vegetação permitem o deslocamento entre áreas protegidas e o encontro de parceiros.');

START TRANSACTION;

INSERT INTO bioma (nome, descricao) VALUES
    ('Amazônia', 'Maior bioma brasileiro')
ON DUPLICATE KEY UPDATE id = id;

INSERT INTO animal (nome, nome_cientifico, descricao) VALUES
    ('Onça-pintada', 'Panthera onca', 'Felino encontrado em diferentes biomas')
ON DUPLICATE KEY UPDATE id = id;

INSERT INTO animal_bioma (id_animal, id_bioma)
SELECT a.id, b.id FROM (
    SELECT 'Panthera onca' AS cientifico, 'Amazônia' AS bioma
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

COMMIT;
DROP TEMPORARY TABLE carga_pergunta;
