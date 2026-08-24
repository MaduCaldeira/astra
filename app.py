import sqlite3
import os
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps

# ============================================================
# CONFIGURAÇÃO DO FLASK
# ============================================================
app = Flask(__name__)
app.secret_key = "astra_secret_2024_super_seguro"

# Obter diretório base do projeto
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_PATH = os.path.join(BASE_DIR, "usuarios.db")

# ============================================================
# FUNÇÕES DE BANCO DE DADOS
# ============================================================

def get_db_connection():
    """
    Cria e retorna uma conexão com o banco de dados SQLite.
    """
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """
    Inicializa o banco de dados com a tabela 'usuarios'.
    Cria automaticamente um usuário de teste caso o banco esteja vazio.
    """
    if os.path.exists(DATABASE_PATH):
        return  # Banco já existe, não fazer nada
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Criar tabela usuarios
    cursor.execute("""
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            senha TEXT NOT NULL,
            data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    conn.close()
    print("✓ Banco de dados criado com sucesso")


def verificar_usuario_existe(usuario):
    """Verifica se um usuário já existe no banco de dados."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM usuarios WHERE usuario = ?", (usuario,))
    existe = cursor.fetchone() is not None
    conn.close()
    return existe


def verificar_email_existe(email):
    """Verifica se um email já está cadastrado."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM usuarios WHERE email = ?", (email,))
    existe = cursor.fetchone() is not None
    conn.close()
    return existe


def autenticar_usuario(usuario, senha):
    """
    Autentica um usuário verificando credenciais no banco de dados.
    
    Args:
        usuario (str): Nome de usuário
        senha (str): Senha em texto plano
        
    Returns:
        dict: Dados do usuário se autenticado, None caso contrário
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, usuario FROM usuarios WHERE usuario = ?", (usuario,))
    user = cursor.fetchone()
    conn.close()
    
    if user:
        # Verificar se a senha está armazenada com hash
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT senha FROM usuarios WHERE usuario = ?", (usuario,))
        row = cursor.fetchone()
        conn.close()
        
        if row and check_password_hash(row['senha'], senha):
            return {'id': user['id'], 'usuario': user['usuario']}
    
    return None


def registrar_usuario(usuario, email, senha):
    """
    Registra um novo usuário no banco de dados.
    
    Args:
        usuario (str): Nome de usuário
        email (str): Email do usuário
        senha (str): Senha em texto plano
        
    Returns:
        tuple: (sucesso: bool, mensagem: str)
    """
    # Validações
    if not usuario or not email or not senha:
        return False, "Todos os campos são obrigatórios!"
    
    if len(usuario) < 3:
        return False, "Usuário deve ter no mínimo 3 caracteres!"
    
    if len(senha) < 6:
        return False, "Senha deve ter no mínimo 6 caracteres!"
    
    if '@' not in email:
        return False, "Email inválido!"
    
    if verificar_usuario_existe(usuario):
        return False, "Este usuário já existe!"
    
    if verificar_email_existe(email):
        return False, "Este email já está cadastrado!"
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        senha_hash = generate_password_hash(senha, method='pbkdf2:sha256')
        
        cursor.execute(
            "INSERT INTO usuarios (usuario, email, senha) VALUES (?, ?, ?)",
            (usuario, email, senha_hash)
        )
        conn.commit()
        conn.close()
        
        return True, "Cadastro realizado com sucesso! Faça login para continuar."
    except Exception as e:
        return False, f"Erro ao cadastrar: {str(e)}"


# ============================================================
# DECORADOR DE PROTEÇÃO DE ROTAS
# ============================================================

def login_necessario(f):
    """Decorador para proteger rotas que requerem autenticação."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'usuario' not in session:
            flash("Você precisa fazer login para acessar esta página!", "warning")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


# ============================================================
# ROTAS DO SISTEMA
# ============================================================

@app.route('/', methods=['GET', 'POST'])
def login():
    """
    Rota de login - página inicial do sistema.
    
    GET: Exibe formulário de login
    POST: Processa autenticação
    """
    if request.method == 'POST':
        usuario = request.form.get('usuario', '').strip()
        senha = request.form.get('senha', '').strip()
        
        if not usuario or not senha:
            flash("Preencha todos os campos!", "danger")
            return redirect(url_for('login'))
        
        user = autenticar_usuario(usuario, senha)
        
        if user:
            session['usuario_id'] = user['id']
            session['usuario'] = user['usuario']
            flash(f"Bem-vindo, {user['usuario']}!", "success")
            return redirect(url_for('astra'))
        else:
            flash("Usuário ou senha inválidos!", "danger")
            return redirect(url_for('login'))
    
    return render_template('login.html')


@app.route('/registro', methods=['GET', 'POST'])
def registro():
    """
    Rota de registro/cadastro de novo usuário.
    
    GET: Exibe formulário de registro
    POST: Processa novo cadastro
    """
    if request.method == 'POST':
        usuario = request.form.get('usuario', '').strip()
        email = request.form.get('email', '').strip()
        senha = request.form.get('senha', '').strip()
        confirmar_senha = request.form.get('confirmar_senha', '').strip()
        
        if senha != confirmar_senha:
            flash("As senhas não coincidem!", "danger")
            return redirect(url_for('registro'))
        
        sucesso, mensagem = registrar_usuario(usuario, email, senha)
        
        if sucesso:
            flash(mensagem, "success")
            return redirect(url_for('login'))
        else:
            flash(mensagem, "danger")
            return redirect(url_for('registro'))
    
    return render_template('registro.html')


@app.route('/astra')
@login_necessario
def astra():
    """
    Rota da página principal ASTRA.
    Apenas usuários autenticados podem acessar.
    """
    usuario = session.get('usuario')
    return render_template('astra.html', usuario=usuario)


@app.route('/logout')
@login_necessario
def logout():
    """
    Rota para fazer logout do sistema.
    Remove a sessão do usuário.
    """
    usuario = session.get('usuario')
    session.clear()
    flash(f"Até logo, {usuario}!", "info")
    return redirect(url_for('login'))


# ============================================================
# TRATAMENTO DE ERROS
# ============================================================

@app.errorhandler(404)
def nao_encontrado(error):
    """Handler para rotas não encontradas (erro 404)."""
    return render_template('erro.html', codigo=404, mensagem="Página não encontrada"), 404


@app.errorhandler(500)
def erro_servidor(error):
    """Handler para erros do servidor (erro 500)."""
    return render_template('erro.html', codigo=500, mensagem="Erro no servidor"), 500


# ============================================================
# INICIALIZAÇÃO DO APLICATIVO
# ============================================================

if __name__ == '__main__':
    print("\n" + "="*60)
    print("INICIANDO ASTRA - SISTEMA DE LOGIN")
    print("="*60)
    
    # Inicializar banco de dados
    init_db()
    
    print(f"✓ Banco de dados: {DATABASE_PATH}")
    print("✓ Servidor iniciando em http://localhost:5000")
    print("="*60 + "\n")
    
    app.run(debug=True, port=5000)