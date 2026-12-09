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

