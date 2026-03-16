# =============================================================
# SISTEMA DE CONTROLE DE ESTOQUE - ATELIÊ DE COSTURA
# Disciplina: Desenvolvimento Web
# Curso: Análise e Desenvolvimento de Sistemas
# =============================================================

from flask import Flask, render_template, request, redirect, url_for, session, flash
from database import conectar

# Inicializa a aplicação Flask
app = Flask(__name__)

# Chave secreta usada para gerenciar as sessões do usuário
app.secret_key = 'atelie_chave_secreta_123'


# -------------------------------------------------------
# ROTA: Login
# -------------------------------------------------------
@app.route('/', methods=['GET', 'POST'])
def login():
    """
    Página de login do sistema.
    GET: exibe o formulário de login.
    POST: valida o usuário e senha no banco de dados.
    """
    if request.method == 'POST':
        usuario = request.form['usuario']
        senha = request.form['senha']

        # Conecta ao banco e verifica se o usuário existe
        conn = conectar()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            'SELECT * FROM usuarios WHERE usuario = %s AND senha = %s',
            (usuario, senha)
        )
        user = cursor.fetchone()
        conn.close()

        if user:
            # Salva o usuário na sessão e redireciona para o dashboard
            session['usuario'] = user['usuario']
            return redirect(url_for('dashboard'))
        else:
            flash('Usuário ou senha incorretos!', 'erro')

    return render_template('login.html')


# -------------------------------------------------------
# ROTA: Logout
# -------------------------------------------------------
@app.route('/logout')
def logout():
    """Remove o usuário da sessão e redireciona para o login."""
    session.pop('usuario', None)
    return redirect(url_for('login'))


# -------------------------------------------------------
# ROTA: Dashboard
# -------------------------------------------------------
@app.route('/dashboard')
def dashboard():
    """
    Página principal do sistema.
    Exibe um resumo do estoque: total de materiais,
    itens com estoque baixo e últimas movimentações.
    """
    if 'usuario' not in session:
        return redirect(url_for('login'))

    conn = conectar()
    cursor = conn.cursor(dictionary=True)

    # Total de materiais cadastrados
    cursor.execute('SELECT COUNT(*) AS total FROM materiais')
    total_materiais = cursor.fetchone()['total']

    # Materiais com quantidade abaixo do mínimo
    cursor.execute(
        'SELECT COUNT(*) AS total FROM materiais WHERE quantidade < quantidade_minima'
    )
    estoque_baixo = cursor.fetchone()['total']

    # Últimas 5 movimentações registradas
    cursor.execute('''
        SELECT m.tipo_movimentacao, m.quantidade, m.data, mat.nome
        FROM movimentacoes m
        JOIN materiais mat ON m.material_id = mat.id
        ORDER BY m.data DESC
        LIMIT 5
    ''')
    ultimas_movimentacoes = cursor.fetchall()

    conn.close()

    return render_template(
        'dashboard.html',
        total_materiais=total_materiais,
        estoque_baixo=estoque_baixo,
        ultimas_movimentacoes=ultimas_movimentacoes
    )


# -------------------------------------------------------
# ROTA: Cadastrar Material
# -------------------------------------------------------
@app.route('/cadastrar_material', methods=['GET', 'POST'])
def cadastrar_material():
    """
    Formulário para cadastrar um novo material no estoque.
    GET: exibe o formulário em branco.
    POST: valida os dados e insere no banco de dados.
    """
    if 'usuario' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        nome = request.form['nome']
        tipo = request.form['tipo']
        quantidade = request.form['quantidade']
        quantidade_minima = request.form['quantidade_minima']

        # Insere o novo material na tabela
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO materiais (nome, tipo, quantidade, quantidade_minima) VALUES (%s, %s, %s, %s)',
            (nome, tipo, quantidade, quantidade_minima)
        )
        conn.commit()
        conn.close()

        flash('Material cadastrado com sucesso!', 'sucesso')
        return redirect(url_for('estoque'))

    return render_template('cadastrar_material.html')


# -------------------------------------------------------
# ROTA: Estoque
# -------------------------------------------------------
@app.route('/estoque')
def estoque():
    """
    Lista todos os materiais cadastrados.
    Itens com quantidade abaixo do mínimo são destacados.
    """
    if 'usuario' not in session:
        return redirect(url_for('login'))

    conn = conectar()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM materiais ORDER BY nome')
    materiais = cursor.fetchall()
    conn.close()

    return render_template('estoque.html', materiais=materiais)


# -------------------------------------------------------
# ROTA: Registrar Movimentação (Entrada ou Saída)
# -------------------------------------------------------
@app.route('/movimentacao', methods=['GET', 'POST'])
def movimentacao():
    """
    Registra entrada ou saída de um material no estoque.
    - Entrada: soma a quantidade ao estoque atual.
    - Saída: subtrai a quantidade do estoque atual.
      Não permite saída maior que o disponível.
    """
    if 'usuario' not in session:
        return redirect(url_for('login'))

    conn = conectar()
    cursor = conn.cursor(dictionary=True)

    # Busca todos os materiais para preencher o select
    cursor.execute('SELECT id, nome, quantidade FROM materiais ORDER BY nome')
    materiais = cursor.fetchall()

    if request.method == 'POST':
        material_id = request.form['material_id']
        tipo_movimentacao = request.form['tipo_movimentacao']
        quantidade = int(request.form['quantidade'])

        # Busca a quantidade atual do material selecionado
        cursor.execute('SELECT quantidade FROM materiais WHERE id = %s', (material_id,))
        material = cursor.fetchone()
        quantidade_atual = material['quantidade']

        if tipo_movimentacao == 'saida':
            # Verifica se há estoque suficiente para a saída
            if quantidade > quantidade_atual:
                flash('Erro: quantidade de saída maior que o estoque disponível!', 'erro')
                conn.close()
                return render_template('movimentacao.html', materiais=materiais)

            nova_quantidade = quantidade_atual - quantidade
        else:
            # Entrada: soma ao estoque atual
            nova_quantidade = quantidade_atual + quantidade

        # Atualiza o estoque na tabela materiais
        cursor.execute(
            'UPDATE materiais SET quantidade = %s WHERE id = %s',
            (nova_quantidade, material_id)
        )

        # Registra a movimentação na tabela movimentacoes
        cursor.execute(
            'INSERT INTO movimentacoes (material_id, tipo_movimentacao, quantidade) VALUES (%s, %s, %s)',
            (material_id, tipo_movimentacao, quantidade)
        )

        conn.commit()
        conn.close()

        flash('Movimentação registrada com sucesso!', 'sucesso')
        return redirect(url_for('estoque'))

    conn.close()
    return render_template('movimentacao.html', materiais=materiais)


# -------------------------------------------------------
# Inicia o servidor Flask
# -------------------------------------------------------
if __name__ == '__main__':
    app.run(debug=True)
