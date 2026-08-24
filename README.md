# 🌟 ASTRA - Sistema de Autenticação

Um sistema completo de login e registro com Flask, SQLite e segurança com hash de senhas.

## 🚀 Início Rápido

### 1. Instalar dependências
```bash
pip install -r requirements.txt
```

### 2. Executar o servidor
```bash
python app.py
```

Acesse em **http://localhost:5000**

## 📋 Recursos

✅ Sistema de login e registro
✅ Banco de dados SQLite
✅ Senhas com hash PBKDF2-SHA256
✅ Sessões seguras
✅ Proteção de rotas
✅ Design responsivo
✅ Interface moderna

## 🗺️ Rotas

| Rota | Método | Descrição |
|------|--------|-----------|
| `/` | GET/POST | Login (página inicial) |
| `/registro` | GET/POST | Cadastro de novo usuário |
| `/astra` | GET | Página principal (protegida) |
| `/logout` | GET | Fazer logout |

## 🔐 Segurança

- Senhas criptografadas com **PBKDF2-SHA256**
- Validação com `check_password_hash()`
- Sessões no servidor
- Prepared statements (proteção contra SQL injection)
- Proteção de rotas com decorador `@login_necessario`

## 💾 Banco de Dados

Tabela `usuarios`:
- `id` - Chave primária
- `usuario` - Nome de usuário (único)
- `email` - Email (único)
- `senha` - Senha com hash
- `data_cadastro` - Data de criação

## 📁 Estrutura

```
astra/
├── app.py                 # Aplicativo principal
├── requirements.txt       # Dependências
├── usuarios.db           # Banco de dados
├── templates/
│   ├── login.html        # Página de login
│   ├── registro.html     # Página de registro
│   ├── astra.html        # Página principal
│   └── erro.html         # Página de erro
└── static/
    └── css/
        └── style.css     # Estilos
```

## 🛠️ Como Usar

### Fazer Login
1. Abra http://localhost:5000
2. Clique em "Cadastre-se aqui" para criar uma conta
3. Preencha usuário, email e senha
4. Clique em "Cadastrar"
5. Faça login com suas credenciais

### Página Principal
Após logar, você verá a página ASTRA com:
- Planeta 3D em Three.js
- Menu de eventos
- Botão de logout no topo

## 📝 Validações

**Usuário:**
- Mínimo 3 caracteres
- Deve ser único

**Email:**
- Formato válido
- Deve ser único

**Senha:**
- Mínimo 6 caracteres
- Confirmação obrigatória
- Armazenada com hash seguro

## 🐛 Troubleshooting

**Erro: "ModuleNotFoundError"**
→ Instale as dependências: `pip install -r requirements.txt`

**Erro: "Banco de dados está bloqueado"**
→ Feche outras instâncias e tente novamente

**Página não carrega**
→ Verifique se o servidor está rodando em http://localhost:5000

## 📞 Suporte

Para dúvidas, verifique:
1. Se as dependências estão instaladas
2. Se a porta 5000 está disponível
3. Se o arquivo `usuarios.db` foi criado
4. Os logs do servidor Flask

---

**Desenvolvido com ❤️ para ASTRA**
