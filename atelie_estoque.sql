CREATE DATABASE IF NOT EXISTS atelie_estoque
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;


USE atelie_estoque;


-- Tabela de usuários do sistema (login)
CREATE TABLE IF NOT EXISTS usuarios (
    id       INT AUTO_INCREMENT PRIMARY KEY,
    usuario  VARCHAR(50)  NOT NULL UNIQUE,
    senha    VARCHAR(100) NOT NULL
);


-- Tabela de materiais do ateliê (estoque)
CREATE TABLE IF NOT EXISTS materiais (
    id                INT AUTO_INCREMENT PRIMARY KEY,
    nome              VARCHAR(100) NOT NULL,
    tipo              VARCHAR(50)  NOT NULL,
    quantidade        DECIMAL(10, 2) NOT NULL DEFAULT 0,
    quantidade_minima DECIMAL(10, 2) NOT NULL DEFAULT 0
);


-- Tabela de movimentações (entradas e saídas)
CREATE TABLE IF NOT EXISTS movimentacoes (
    id                 INT AUTO_INCREMENT PRIMARY KEY,
    material_id        INT          NOT NULL,
    tipo_movimentacao  ENUM('entrada', 'saida') NOT NULL,
    quantidade         DECIMAL(10, 2) NOT NULL,
    data               DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (material_id) REFERENCES materiais(id)
);


