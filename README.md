# 🧵 Sistema de Controle de Estoque — Ateliê de Costura

Projeto acadêmico desenvolvido em Python + Flask + MySQL.
Disciplina: Desenvolvimento Web — ADS 3º Semestre.

---

## 📁 Estrutura do Projeto

```
atelie_estoque/
├── app.py                    # Rotas e lógica principal (Flask)
├── database.py               # Conexão com o MySQL + script SQL
├── requirements.txt          # Dependências Python
├── templates/
│   ├── base.html             # Template base com sidebar
│   ├── login.html            # Tela de login
│   ├── dashboard.html        # Página inicial com resumo
│   ├── cadastrar_material.html  # Formulário de cadastro
│   ├── estoque.html          # Listagem de materiais
│   └── movimentacao.html     # Registro de entrada/saída
└── static/
    └── style.css             # Estilos do sistema
```

---

## ⚙️ Como Configurar e Rodar

### 1. Pré-requisitos
- Python 3.10 ou superior
- MySQL instalado e rodando

### 2. Instalar as dependências
```bash
pip install -r requirements.txt
```

### 3. Criar o banco de dados
Abra o MySQL e execute o script SQL abaixo (ou descomente o bloco
no final do arquivo `database.py` e execute `python database.py`):

```sql
CREATE DATABASE IF NOT EXISTS atelie_estoque
    CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE atelie_estoque;

CREATE TABLE IF NOT EXISTS usuarios (
    id       INT AUTO_INCREMENT PRIMARY KEY,
    usuario  VARCHAR(50)  NOT NULL UNIQUE,
    senha    VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS materiais (
    id                INT AUTO_INCREMENT PRIMARY KEY,
    nome              VARCHAR(100) NOT NULL,
    tipo              VARCHAR(50)  NOT NULL,
    quantidade        DECIMAL(10, 2) NOT NULL DEFAULT 0,
    quantidade_minima DECIMAL(10, 2) NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS movimentacoes (
    id                INT AUTO_INCREMENT PRIMARY KEY,
    material_id       INT NOT NULL,
    tipo_movimentacao ENUM('entrada', 'saida') NOT NULL,
    quantidade        DECIMAL(10, 2) NOT NULL,
    data              DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (material_id) REFERENCES materiais(id)
);

-- Usuário padrão para testes: admin / 1234
INSERT IGNORE INTO usuarios (usuario, senha) VALUES ('admin', '1234');
```

### 4. Configurar a conexão no database.py
Edite o arquivo `database.py` e altere os dados de conexão:
```python
host='localhost'
user='root'
password='sua_senha'   # <-- coloque sua senha aqui
database='atelie_estoque'
```

### 5. Rodar o sistema
```bash
python app.py
```
Acesse no navegador: **http://localhost:5000**

---

## 🔐 Acesso padrão
| Usuário | Senha |
|---------|-------|
| admin   | 1234  |

---

## ✅ Funcionalidades
- Login com validação no banco de dados
- Cadastro de materiais (tecido, linha, botão, zíper, etc.)
- Registro de entrada de materiais no estoque
- Registro de saída (com validação de quantidade disponível)
- Visualização do estoque com destaque em vermelho para itens abaixo do mínimo
- Dashboard com resumo e últimas movimentações
