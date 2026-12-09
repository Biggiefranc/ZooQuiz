-- MySQL 8.0.16+. Selecione o banco do ZooQuiz e execute o arquivo inteiro com o jogo parado.
-- No VS Code, a extensão MSSQL valida T-SQL. Execute este arquivo com um cliente MySQL.

SET @zooquiz_migrar = FALSE;

-- Localiza a chave pelo relacionamento, mesmo se ela tiver recebido outro nome.
SELECT COUNT(*), MAX(k.CONSTRAINT_NAME), MAX(r.DELETE_RULE), MAX(r.UPDATE_RULE)
INTO @zooquiz_total_fks, @zooquiz_fk_atual, @zooquiz_regra_exclusao, @zooquiz_regra_atualizacao
FROM information_schema.KEY_COLUMN_USAGE AS k
JOIN information_schema.REFERENTIAL_CONSTRAINTS AS r
    ON r.CONSTRAINT_SCHEMA = k.CONSTRAINT_SCHEMA
    AND r.CONSTRAINT_NAME = k.CONSTRAINT_NAME
    AND r.TABLE_NAME = k.TABLE_NAME
WHERE k.TABLE_SCHEMA = DATABASE()
    AND LOWER(k.TABLE_NAME) = 'respostas_usuarios'
    AND k.COLUMN_NAME = 'id_perguntas'
    AND k.REFERENCED_TABLE_SCHEMA = DATABASE()
    AND LOWER(k.REFERENCED_TABLE_NAME) = 'perguntas'
    AND k.REFERENCED_COLUMN_NAME = 'id';

DROP TEMPORARY TABLE IF EXISTS zooquiz_verificacao_migracao;
CREATE TEMPORARY TABLE zooquiz_verificacao_migracao (
    schema_ok BOOLEAN NOT NULL,
    biomas_ok BOOLEAN NOT NULL,
    usuarios_ok BOOLEAN NOT NULL,
    perguntas_ok BOOLEAN NOT NULL,
    respostas_ok BOOLEAN NOT NULL,
    relacionamentos_ok BOOLEAN NOT NULL,
    fk_ok BOOLEAN NOT NULL,
    CONSTRAINT schema_zooquiz_innodb_completo CHECK (schema_ok = TRUE),
    CONSTRAINT sem_biomas_duplicados CHECK (biomas_ok = TRUE),
    CONSTRAINT sem_usuarios_duplicados CHECK (usuarios_ok = TRUE),
    CONSTRAINT sem_perguntas_com_pontos_negativos CHECK (perguntas_ok = TRUE),
    CONSTRAINT sem_respostas_com_pontos_negativos CHECK (respostas_ok = TRUE),
    CONSTRAINT sem_respostas_com_pergunta_ausente CHECK (relacionamentos_ok = TRUE),
    CONSTRAINT chave_estrangeira_da_pergunta_sem_ambiguidade CHECK (fk_ok = TRUE)
) ENGINE=InnoDB;

INSERT INTO zooquiz_verificacao_migracao
SELECT (
    SELECT COUNT(*) = 5 FROM information_schema.tables
    WHERE table_schema = DATABASE() AND engine = 'InnoDB'
      AND LOWER(table_name) IN ('bioma', 'animal', 'usuarios', 'perguntas', 'respostas_usuarios')
), NOT EXISTS (
    SELECT 1 FROM Bioma
    GROUP BY CONVERT(nome USING utf8mb4) COLLATE utf8mb4_0900_as_ci
    HAVING COUNT(*) > 1
), NOT EXISTS (
    SELECT 1 FROM Usuarios
    GROUP BY CONVERT(nome USING utf8mb4) COLLATE utf8mb4_0900_as_ci
    HAVING COUNT(*) > 1
), NOT EXISTS (
    SELECT 1 FROM Perguntas WHERE pontuacao < 0
), NOT EXISTS (
    SELECT 1 FROM Respostas_Usuarios WHERE pontuacao_total < 0
), NOT EXISTS (
    SELECT 1 FROM Respostas_Usuarios AS r
    LEFT JOIN Perguntas AS p ON p.id = r.id_perguntas
    WHERE p.id IS NULL
), @zooquiz_total_fks <= 1 AND NOT EXISTS (
    SELECT 1 FROM information_schema.KEY_COLUMN_USAGE AS k
    WHERE k.TABLE_SCHEMA = DATABASE() AND LOWER(k.TABLE_NAME) = 'respostas_usuarios'
      AND k.CONSTRAINT_NAME = @zooquiz_fk_atual AND k.ORDINAL_POSITION > 1
);

-- Se a checagem falhar, a tabela fica vazia e os ALTER são pulados.
SELECT COUNT(*) = 1 INTO @zooquiz_migrar FROM zooquiz_verificacao_migracao;
DROP TEMPORARY TABLE zooquiz_verificacao_migracao;

-- Cada ALTER é independente. A verificação do metadado permite retomar a migração.
SET @alteracao = IF(@zooquiz_migrar AND NOT EXISTS (
    SELECT 1 FROM information_schema.table_constraints
    WHERE table_schema = DATABASE() AND LOWER(table_name) = 'bioma'
      AND constraint_name = 'uq_bioma_nome'
), 'ALTER TABLE Bioma
    MODIFY nome VARCHAR(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_as_ci NOT NULL,
    ADD CONSTRAINT uq_bioma_nome UNIQUE (nome)', 'DO 0');
PREPARE migracao FROM @alteracao;
EXECUTE migracao;
DEALLOCATE PREPARE migracao;

SET @alteracao = IF(@zooquiz_migrar AND NOT EXISTS (
    SELECT 1 FROM information_schema.table_constraints
    WHERE table_schema = DATABASE() AND LOWER(table_name) = 'usuarios'
      AND constraint_name = 'uq_usuarios_nome'
), 'ALTER TABLE Usuarios
    MODIFY nome VARCHAR(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_as_ci NOT NULL,
    ADD CONSTRAINT uq_usuarios_nome UNIQUE (nome)', 'DO 0');
PREPARE migracao FROM @alteracao;
EXECUTE migracao;
DEALLOCATE PREPARE migracao;

SET @alteracao = IF(@zooquiz_migrar AND NOT EXISTS (
    SELECT 1 FROM information_schema.table_constraints
    WHERE table_schema = DATABASE() AND LOWER(table_name) = 'perguntas'
      AND constraint_name = 'chk_perguntas_pontuacao'
), 'ALTER TABLE Perguntas ADD CONSTRAINT chk_perguntas_pontuacao CHECK (pontuacao >= 0)', 'DO 0');
PREPARE migracao FROM @alteracao;
EXECUTE migracao;
DEALLOCATE PREPARE migracao;

SET @alteracao = IF(@zooquiz_migrar AND EXISTS (
    SELECT 1 FROM information_schema.columns
    WHERE table_schema = DATABASE() AND LOWER(table_name) = 'perguntas'
      AND column_name = 'pontuacao' AND NOT (column_default <=> '10')
), 'ALTER TABLE Perguntas ALTER COLUMN pontuacao SET DEFAULT 10', 'DO 0');
PREPARE migracao FROM @alteracao;
EXECUTE migracao;
DEALLOCATE PREPARE migracao;

SET @alteracao = IF(@zooquiz_migrar AND NOT EXISTS (
    SELECT 1 FROM information_schema.table_constraints
    WHERE table_schema = DATABASE() AND LOWER(table_name) = 'respostas_usuarios'
      AND constraint_name = 'chk_respostas_pontuacao'
), 'ALTER TABLE Respostas_Usuarios ADD CONSTRAINT chk_respostas_pontuacao CHECK (pontuacao_total >= 0)', 'DO 0');
PREPARE migracao FROM @alteracao;
EXECUTE migracao;
DEALLOCATE PREPARE migracao;

SET @alteracao = IF(@zooquiz_migrar AND (
    @zooquiz_fk_atual IS NULL OR @zooquiz_regra_exclusao NOT IN ('RESTRICT', 'NO ACTION')
), CONCAT(
    'ALTER TABLE Respostas_Usuarios ',
    IF(@zooquiz_fk_atual IS NULL, '', CONCAT(
        'DROP FOREIGN KEY `', REPLACE(@zooquiz_fk_atual, '`', '``'), '`, '
    )),
    'ADD CONSTRAINT fk_respostas_pergunta FOREIGN KEY (id_perguntas) REFERENCES Perguntas(id)',
    ' ON DELETE RESTRICT ON UPDATE ', COALESCE(@zooquiz_regra_atualizacao, 'NO ACTION')
), 'DO 0');
PREPARE migracao FROM @alteracao;
EXECUTE migracao;
DEALLOCATE PREPARE migracao;
