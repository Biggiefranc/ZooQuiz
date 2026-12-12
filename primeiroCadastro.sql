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
    d VARCHAR(255) NOT NULL
) DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

INSERT INTO carga_pergunta VALUES
    ('panthera-onca-01', 'Panthera onca', 'Qual é o nome científico da onça-pintada?', 10, 'Facil', 1, 'Panthera onca', 'Panthera leo', 'Felis catus', 'Canis lupus'),
    ('panthera-onca-02', 'Panthera onca', 'Qual é a principal característica da pelagem da onça-pintada?', 10, 'Facil', 2, 'Pelagem totalmente branca', 'Manchas em formato de rosetas', 'Pelagem totalmente preta em todos os indivíduos', 'Faixas semelhantes às de uma zebra'),
    ('panthera-onca-03', 'Panthera onca', 'Em qual continente está localizada a Amazônia?', 10, 'Facil', 3, 'África', 'Europa', 'América do Sul', 'Ásia'),
    ('panthera-onca-04', 'Panthera onca', 'A onça-pintada é classificada como qual tipo de animal?', 10, 'Facil', 4, 'Réptil', 'Anfíbio', 'Ave', 'Mamífero'),
    ('panthera-onca-05', 'Panthera onca', 'Qual é a principal função ecológica da onça-pintada?', 20, 'Medio', 2, 'Produzir alimento para as plantas', 'Controlar populações de outros animais', 'Polinizar todas as árvores da floresta', 'Decompor folhas e troncos'),
    ('panthera-onca-06', 'Panthera onca', 'Qual ambiente pode ser utilizado pela onça-pintada na Amazônia?', 20, 'Medio', 3, 'Somente regiões desérticas', 'Apenas ambientes urbanos', 'Florestas e áreas próximas a rios', 'Exclusivamente regiões de neve'),
    ('panthera-onca-07', 'Panthera onca', 'Qual atividade humana representa uma ameaça à sobrevivência da onça-pintada?', 20, 'Medio', 4, 'Preservação de áreas naturais', 'Criação de parques ambientais', 'Recuperação de florestas', 'Desmatamento e perda de habitat'),
    ('panthera-onca-08', 'Panthera onca', 'Por que a onça-pintada é considerada uma espécie importante para o equilíbrio ecológico?', 30, 'Dificil', 1, 'Porque regula populações de presas e contribui para o equilíbrio da cadeia alimentar', 'Porque dispersa sementes ao se alimentar principalmente de frutos', 'Porque controla insetos que se alimentam de árvores jovens', 'Porque recicla nutrientes ao se alimentar de folhas e frutos caídos'),
    ('panthera-onca-09', 'Panthera onca', 'Qual pode ser uma consequência da fragmentação do habitat da onça-pintada?', 30, 'Dificil', 3, 'Aumento do fluxo genético entre grupos agora separados', 'Ampliação da área contínua disponível para cada indivíduo', 'Isolamento de populações e redução do fluxo genético', 'Aumento da oferta de parceiros de outros fragmentos'),
    ('panthera-onca-10', 'Panthera onca', 'Qual estratégia contribui para a conservação da onça-pintada em grandes áreas naturais?', 30, 'Dificil', 2, 'Isolar cada reserva com barreiras que impeçam a passagem das onças', 'Proteger habitats e conectar fragmentos florestais', 'Usar estradas de tráfego intenso como principais rotas entre reservas', 'Dividir a área protegida em fragmentos menores e desconectados');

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
