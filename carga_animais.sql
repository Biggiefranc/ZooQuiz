-- Execute depois de preparar o schema de perguntas no banco do ZooQuiz.
-- Reaproveita biomas e animais cadastrados e mantém os gabaritos existentes.

START TRANSACTION;

INSERT INTO Bioma (nome, descricao)
VALUES ('Amazônia', 'Bioma de florestas e grandes rios'),
       ('Cerrado', 'Bioma com campos, savanas e formações florestais')
ON DUPLICATE KEY UPDATE id = id;

INSERT INTO Animal (nome, nome_cientifico, descricao, id_bioma)
SELECT novos.nome, novos.cientifico, novos.descricao, b.id
FROM (
    SELECT 'Lobo-guará' AS nome, 'Chrysocyon brachyurus' AS cientifico,
           'Canídeo de pernas longas que se alimenta de frutos e pequenos animais' AS descricao,
           'Cerrado' AS bioma
    UNION ALL SELECT 'Tamanduá-bandeira', 'Myrmecophaga tridactyla',
           'Mamífero que captura formigas e cupins com a língua comprida', 'Cerrado'
    UNION ALL SELECT 'Ariranha', 'Pteronura brasiliensis',
           'Mamífero semiaquático que vive em grupos familiares', 'Amazônia'
) AS novos
JOIN Bioma AS b ON b.nome = novos.bioma
WHERE NOT EXISTS (
    SELECT 1 FROM Animal AS a WHERE a.nome = novos.nome AND a.id_bioma = b.id
);

-- Fontes dos gabaritos
-- ICMBio, Canídeos Silvestres e Mamíferos do Brasil.
-- IBGE, guia de fauna da Reserva Ecológica do Roncador.
-- INPA, Bosque da Ciência.
INSERT INTO Perguntas (enunciado, alternativa_a, alternativa_b, alternativa_c, alternativa_d,
                       resposta, pontuacao, dificuldade, id_animal)
SELECT novas.enunciado, novas.a, novas.b, novas.c, novas.d,
       novas.resposta, novas.pontos, novas.dificuldade, animais.id
FROM (
    SELECT 'Lobo-guará' AS animal, 'Cerrado' AS bioma,
           'Qual fruto faz parte da dieta do lobo-guará e também é chamado fruta-do-lobo?' AS enunciado,
           'Murici' AS a, 'Lobeira' AS b, 'Pequi' AS c, 'Araticum' AS d,
           'B' AS resposta, 10 AS pontos, 'Facil' AS dificuldade
    UNION ALL SELECT 'Lobo-guará', 'Cerrado',
           'Qual descrição corresponde à alimentação do lobo-guará?',
           'Especializada em insetos', 'Baseada principalmente em peixes',
           'Variada, com frutos e pequenos animais', 'Formada principalmente por folhas e brotos',
           'C', 20, 'Medio'
    UNION ALL SELECT 'Tamanduá-bandeira', 'Cerrado',
           'Com que estrutura o tamanduá-bandeira recolhe formigas e cupins do ninho?',
           'Língua longa e pegajosa', 'Garras dianteiras', 'Dentes incisivos', 'Lábios grossos',
           'A', 10, 'Facil'
    UNION ALL SELECT 'Tamanduá-bandeira', 'Cerrado',
           'Como a mãe tamanduá-bandeira costuma transportar seu filhote?',
           'Entre as patas dianteiras', 'Segurando-o pela pele da nuca',
           'Dentro de uma bolsa abdominal', 'Sobre o dorso, agarrado à pelagem',
           'D', 20, 'Medio'
    UNION ALL SELECT 'Ariranha', 'Amazônia',
           'Qual alimento é a base da dieta da ariranha?',
           'Frutos de palmeiras', 'Peixes', 'Raízes de plantas aquáticas', 'Insetos terrestres',
           'B', 10, 'Facil'
    UNION ALL SELECT 'Ariranha', 'Amazônia',
           'Como costuma ser formado um grupo de ariranhas?',
           'Apenas por filhotes de grupos diferentes', 'Apenas por machos adultos sem parentesco',
           'Por um casal reprodutor e seus descendentes', 'Por indivíduos que só se encontram para reproduzir',
           'C', 20, 'Medio'
) AS novas
JOIN Bioma AS b ON b.nome = novas.bioma
JOIN (
    SELECT MIN(id) AS id, nome, id_bioma FROM Animal GROUP BY nome, id_bioma
) AS animais ON animais.nome = novas.animal AND animais.id_bioma = b.id
WHERE NOT EXISTS (
    SELECT 1 FROM Perguntas AS p WHERE p.enunciado = novas.enunciado AND p.id_animal = animais.id
);

COMMIT;
