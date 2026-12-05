-- =========================================
-- TABELA: BIOMA
-- =========================================
CREATE TABLE Bioma (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    descricao TEXT
);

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
);

-- =========================================
-- TABELA: USUARIOS
-- =========================================
CREATE TABLE Usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL
);

-- =========================================
-- TABELA: PERGUNTAS
-- =========================================
CREATE TABLE Perguntas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    enunciado TEXT NOT NULL,
    resposta VARCHAR(255) NOT NULL,
    pontuacao INT NOT NULL DEFAULT 0,
    id_animal INT NOT NULL,

    FOREIGN KEY (id_animal)
        REFERENCES Animal(id)
        ON DELETE CASCADE
);

-- =========================================
-- TABELA: RESPOSTAS_USUARIOS
-- =========================================
CREATE TABLE Respostas_Usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_usuario INT NOT NULL,
    id_perguntas INT NOT NULL,
    pontuacao_total INT NOT NULL DEFAULT 0,

    UNIQUE (id_usuario, id_perguntas),

    FOREIGN KEY (id_usuario)
        REFERENCES Usuarios(id)
        ON DELETE CASCADE,

    FOREIGN KEY (id_perguntas)
        REFERENCES Perguntas(id)
        ON DELETE CASCADE
);
