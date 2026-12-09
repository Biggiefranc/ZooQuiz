-- =========================================
-- TABELA: BIOMA
-- =========================================
CREATE TABLE Bioma (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_as_ci NOT NULL,
    descricao TEXT,
    CONSTRAINT uq_bioma_nome UNIQUE (nome)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- =========================================
-- TABELA: ANIMAL
-- =========================================
CREATE TABLE Animal (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    nome_cientifico VARCHAR(100),
    descricao TEXT,
    id_bioma INT NOT NULL,

    FOREIGN KEY (id_bioma)
        REFERENCES Bioma(id)
        ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- =========================================
-- TABELA: USUARIOS
-- =========================================
CREATE TABLE Usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_as_ci NOT NULL,
    CONSTRAINT uq_usuarios_nome UNIQUE (nome)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- =========================================
-- TABELA: PERGUNTAS
-- =========================================
CREATE TABLE Perguntas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    enunciado TEXT NOT NULL,
    resposta VARCHAR(255) NOT NULL,
    pontuacao INT NOT NULL DEFAULT 10,
    id_animal INT NOT NULL,
    alternativa_a VARCHAR(255) NOT NULL,
    alternativa_b VARCHAR(255) NOT NULL,
    alternativa_c VARCHAR(255) NOT NULL,
    alternativa_d VARCHAR(255) NOT NULL,
    dificuldade ENUM('Facil', 'Medio', 'Dificil') NOT NULL,

    CONSTRAINT chk_perguntas_pontuacao CHECK (pontuacao >= 0),
    CONSTRAINT chk_perguntas_gabarito CHECK (CAST(resposta AS BINARY) IN ('A', 'B', 'C', 'D')),
    FOREIGN KEY (id_animal)
        REFERENCES Animal(id)
        ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- =========================================
-- TABELA: RESPOSTAS_USUARIOS
-- =========================================
CREATE TABLE Respostas_Usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_usuario INT NOT NULL,
    id_perguntas INT NOT NULL,
    pontuacao_total INT NOT NULL DEFAULT 0,

    UNIQUE (id_usuario, id_perguntas),
    CONSTRAINT chk_respostas_pontuacao CHECK (pontuacao_total >= 0),

    FOREIGN KEY (id_usuario)
        REFERENCES Usuarios(id)
        ON DELETE CASCADE,

    CONSTRAINT fk_respostas_pergunta FOREIGN KEY (id_perguntas)
        REFERENCES Perguntas(id)
        ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;


INSERT INTO Bioma (nome, descricao)
VALUES ('Amazônia', 'Maior bioma brasileiro');

INSERT INTO Animal
(nome, nome_cientifico, descricao, id_bioma)
VALUES
('Onça-pintada', 'Panthera onca',
 'Felino encontrado em diferentes biomas', 1);

-- =========================================
-- PERGUNTAS FACEIS (10 PONTOS)
-- =========================================

INSERT INTO Perguntas
(enunciado, alternativa_a, alternativa_b, alternativa_c, alternativa_d, resposta, pontuacao, dificuldade, id_animal)
VALUES

(
'Qual é o nome científico da onça-pintada?',
'Panthera onca',
'Panthera leo',
'Felis catus',
'Canis lupus',
'A', 10, 'Facil', 1
),

(
'Qual é a principal característica da pelagem da onça-pintada?',
'Pelagem totalmente branca',
'Manchas em formato de rosetas',
'Pelagem totalmente preta em todos os indivíduos',
'Faixas semelhantes às de uma zebra',
'B', 10, 'Facil', 1
),

(
'Em qual continente está localizada a Amazônia?',
'África',
'Europa',
'América do Sul',
'Ásia',
'C', 10, 'Facil', 1
),

(
'A onça-pintada é classificada como qual tipo de animal?',
'Réptil',
'Anfíbio',
'Ave',
'Mamífero',
'D', 10, 'Facil', 1
);


-- =========================================
-- PERGUNTAS MEDIAS (20 PONTOS)
-- =========================================

INSERT INTO Perguntas
(enunciado, alternativa_a, alternativa_b, alternativa_c, alternativa_d, resposta, pontuacao, dificuldade, id_animal)
VALUES

(
'Qual é a principal função ecológica da onça-pintada?',
'Produzir alimento para as plantas',
'Controlar populações de outros animais',
'Polinizar todas as árvores da floresta',
'Decompor folhas e troncos',
'B', 20, 'Medio', 1
),

(
'Qual ambiente pode ser utilizado pela onça-pintada na Amazônia?',
'Somente regiões desérticas',
'Apenas ambientes urbanos',
'Florestas e áreas próximas a rios',
'Exclusivamente regiões de neve',
'C', 20, 'Medio', 1
),

(
'Qual atividade humana representa uma ameaça à sobrevivência da onça-pintada?',
'Preservação de áreas naturais',
'Criação de parques ambientais',
'Recuperação de florestas',
'Desmatamento e perda de habitat',
'D', 20, 'Medio', 1
);


-- =========================================
-- PERGUNTAS DIFICIEIS (30 PONTOS)
-- =========================================

INSERT INTO Perguntas
(enunciado, alternativa_a, alternativa_b, alternativa_c, alternativa_d, resposta, pontuacao, dificuldade, id_animal)
VALUES

(
'Por que a onça-pintada é considerada uma espécie importante para o equilíbrio ecológico?',
'Porque regula populações de presas e contribui para o equilíbrio da cadeia alimentar',
'Porque dispersa sementes ao se alimentar principalmente de frutos',
'Porque controla insetos que se alimentam de árvores jovens',
'Porque recicla nutrientes ao se alimentar de folhas e frutos caídos',
'A', 30, 'Dificil', 1
),

(
'Qual pode ser uma consequência da fragmentação do habitat da onça-pintada?',
'Aumento do fluxo genético entre grupos agora separados',
'Ampliação da área contínua disponível para cada indivíduo',
'Isolamento de populações e redução do fluxo genético',
'Aumento da oferta de parceiros de outros fragmentos',
'C', 30, 'Dificil', 1
),

(
'Qual estratégia contribui para a conservação da onça-pintada em grandes áreas naturais?',
'Isolar cada reserva com barreiras que impeçam a passagem das onças',
'Proteger habitats e conectar fragmentos florestais',
'Usar estradas de tráfego intenso como principais rotas entre reservas',
'Dividir a área protegida em fragmentos menores e desconectados',
'B', 30, 'Dificil', 1
);


-- CADASTRO DE UM USUARIO DE TESTE

INSERT INTO Usuarios (nome)
VALUES ('Usuario Teste');

-- CRIACAO DO REGISTRO DE PONTUACAO

/*
INSERT INTO Respostas_Usuarios
(id_usuario, pontuacao_total)
VALUES (1, 0);

INSERT INTO Respostas_Usuarios
(id_usuario, id_perguntas, pontuacao_total)
VALUES (1, 1, 0);
*/

SELECT
    u.nome,
    ru.pontuacao_total
FROM Usuarios u
INNER JOIN Respostas_Usuarios ru
    ON u.id = ru.id_usuario
ORDER BY ru.pontuacao_total DESC;
