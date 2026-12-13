-- Estrutura do ZooQuiz. Execute em um banco vazio.

CREATE TABLE bioma (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) COLLATE utf8mb4_0900_as_ci NOT NULL UNIQUE,
    descricao TEXT,
    arquivado_em TIMESTAMP NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE animal (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    nome_cientifico VARCHAR(100) UNIQUE,
    descricao TEXT,
    arquivado_em TIMESTAMP NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE animal_bioma (
    id_animal INT NOT NULL,
    id_bioma INT NOT NULL,
    PRIMARY KEY (id_animal, id_bioma),
    CONSTRAINT fk_animal_bioma_animal FOREIGN KEY (id_animal) REFERENCES animal(id) ON DELETE RESTRICT,
    CONSTRAINT fk_animal_bioma_bioma FOREIGN KEY (id_bioma) REFERENCES bioma(id) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE usuario (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) COLLATE utf8mb4_0900_as_ci NOT NULL UNIQUE,
    criado_em TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE pergunta (
    id INT AUTO_INCREMENT PRIMARY KEY,
    codigo_carga VARCHAR(80) UNIQUE,
    id_animal INT NOT NULL,
    enunciado TEXT NOT NULL,
    explicacao TEXT,
    pontuacao INT NOT NULL DEFAULT 10,
    dificuldade ENUM('Facil', 'Medio', 'Dificil') NOT NULL,
    id_alternativa_correta TINYINT UNSIGNED,
    arquivado_em TIMESTAMP NULL DEFAULT NULL,
    CONSTRAINT chk_pergunta_pontuacao CHECK (pontuacao >= 0),
    CONSTRAINT fk_pergunta_animal FOREIGN KEY (id_animal) REFERENCES animal(id) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- O ID da alternativa é local à pergunta. A letra exibida é sorteada no terminal.
CREATE TABLE alternativa (
    id_pergunta INT NOT NULL,
    id TINYINT UNSIGNED NOT NULL,
    texto VARCHAR(255) NOT NULL,
    PRIMARY KEY (id_pergunta, id),
    CONSTRAINT chk_alternativa_id CHECK (id BETWEEN 1 AND 26),
    CONSTRAINT chk_alternativa_texto CHECK (CHAR_LENGTH(TRIM(texto)) > 0),
    CONSTRAINT fk_alternativa_pergunta FOREIGN KEY (id_pergunta) REFERENCES pergunta(id) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- A pergunta começa sem gabarito. Depois do cadastro das opções, a FK garante
-- que a alternativa correta pertence à própria pergunta.
ALTER TABLE pergunta
    ADD CONSTRAINT fk_pergunta_gabarito FOREIGN KEY (id, id_alternativa_correta)
        REFERENCES alternativa(id_pergunta, id) ON DELETE RESTRICT;

-- Pontos são históricos. NULL na escolha ou na data identifica dados legados desconhecidos.
CREATE TABLE tentativa (
    id_usuario INT NOT NULL,
    id_pergunta INT NOT NULL,
    id_alternativa_escolhida TINYINT UNSIGNED,
    pontos_ganhos INT NOT NULL DEFAULT 0,
    respondido_em TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id_usuario, id_pergunta),
    CONSTRAINT chk_tentativa_pontos CHECK (pontos_ganhos >= 0),
    CONSTRAINT fk_tentativa_usuario FOREIGN KEY (id_usuario) REFERENCES usuario(id) ON DELETE CASCADE,
    CONSTRAINT fk_tentativa_pergunta FOREIGN KEY (id_pergunta) REFERENCES pergunta(id) ON DELETE RESTRICT,
    CONSTRAINT fk_tentativa_alternativa FOREIGN KEY (id_pergunta, id_alternativa_escolhida)
        REFERENCES alternativa(id_pergunta, id) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Cada encontro pertence ao cenário escolhido para a missão.
CREATE TABLE encontro_campo (
    codigo VARCHAR(50) PRIMARY KEY,
    id_bioma INT NOT NULL,
    id_animal INT NOT NULL,
    ordem SMALLINT UNSIGNED NOT NULL,
    titulo VARCHAR(100) NOT NULL,
    UNIQUE (id_bioma, ordem),
    FOREIGN KEY (id_bioma) REFERENCES bioma(id) ON DELETE RESTRICT,
    FOREIGN KEY (id_animal) REFERENCES animal(id) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Uma observação entra uma única vez no diário de cada jogador.
CREATE TABLE nota_campo (
    id_usuario INT NOT NULL,
    encontro VARCHAR(50) NOT NULL,
    chave VARCHAR(50) NOT NULL,
    texto VARCHAR(500) NOT NULL,
    anotado_em TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    PRIMARY KEY (id_usuario, encontro, chave),
    FOREIGN KEY (id_usuario) REFERENCES usuario(id) ON DELETE CASCADE,
    FOREIGN KEY (encontro) REFERENCES encontro_campo(codigo) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
