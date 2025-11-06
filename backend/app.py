from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__, static_folder='static')

# Página inicial (login)
LOGIN_TEMPLATE = '''
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <title>Veste Bem</title>
    <style>
        body {
            background-color: #f3f3f3;
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 0;
        }
        .wrapper {
            max-width: 600px;
            margin: 0 auto;
            padding: 40px 20px;
            background-color: white;
            box-shadow: 0 0 20px rgba(0,0,0,0.1);
            border-radius: 20px;
            margin-top: 60px;
        }
        .header {
            text-align: center;
            margin-bottom: 30px;
        }
        .header h1 {
            font-size: 32px;
            color: #6B4C7A;
            margin-bottom: 10px;
        }
        .logo-placeholder {
            width: 120px;
            height: 120px;
            margin: 0 auto 20px;
        }
        .logo-placeholder img {
            width: 100%;
            height: 100%;
            object-fit: contain;
            border-radius: 10px;
        }
        h2 {
            font-size: 22px;
            margin-bottom: 10px;
            text-align: center;
        }
        p {
            font-size: 16px;
            color: #555;
            margin-bottom: 20px;
            text-align: center;
        }
        input[type="email"] {
            width: 100%;
            padding: 12px;
            border: 1px solid #ccc;
            border-radius: 10px;
            margin-bottom: 20px;
            font-size: 16px;
        }
        .btn {
            width: 100%;
            padding: 12px;
            background-color: #6B4C7A;
            color: white;
            border: none;
            border-radius: 10px;
            font-size: 16px;
            cursor: pointer;
            margin-bottom: 10px;
        }
        .btn-google, .btn-apple {
            background-color: #eee;
            color: #333;
            font-weight: bold;
        }
        .terms {
            font-size: 12px;
            color: #888;
            text-align: center;
            margin-top: 20px;
        }
        .link {
            text-align: center;
            margin-top: 20px;
        }
        .link a {
            color: #6B4C7A;
            text-decoration: none;
            font-weight: bold;
        }
    </style>
</head>
<body>
    <div class="wrapper">
        <div class="header">
            <h1>Veste Bem</h1>
            <div class="logo-placeholder">
                <img src="{{ url_for('static', filename='logo.png') }}" alt="Logo Veste Bem">
            </div>
        </div>
        <h2>Criar uma conta</h2>
        <p>Informe seu e-mail para acessar este aplicativo</p>
        <form method="POST">
            <input type="email" name="email" placeholder="email@exemplo.com" required>
            <button type="submit" class="btn">Continuar</button>
        </form>
        <button class="btn btn-google">Continuar com o Google</button>
        <button class="btn btn-apple">Continuar com a Apple</button>
        <div class="terms">
            Ao continuar, você concorda com os Termos de Serviço e Política de Privacidade
        </div>
        <div class="link">
            <a href="/cadastro">Não tem conta? Cadastre-se</a>
        </div>
    </div>
</body>
</html>
'''

# Página de cadastro atualizada
CADASTRO_TEMPLATE = '''
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <title>Cadastro - Veste Bem</title>
    <style>
        body {
            background-color: #f3f3f3;
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 0;
        }
        .wrapper {
            max-width: 650px;
            margin: 0 auto;
            padding: 40px 20px;
            background-color: white;
            box-shadow: 0 0 20px rgba(0,0,0,0.1);
            border-radius: 20px;
            margin-top: 60px;
        }
        .header {
            text-align: center;
            margin-bottom: 30px;
        }
        .header h1 {
            font-size: 32px;
            color: #6B4C7A;
            margin-bottom: 10px;
        }
        .logo-placeholder {
            width: 120px;
            height: 120px;
            margin: 0 auto 20px;
        }
        .logo-placeholder img {
            width: 100%;
            height: 100%;
            object-fit: contain;
            border-radius: 10px;
        }
        h2 {
            font-size: 22px;
            margin-bottom: 20px;
            text-align: center;
        }
        label {
            display: block;
            font-weight: bold;
            margin-bottom: 8px;
        }
        form input, form select {
            width: 100%;
            padding: 12px;
            border: 1px solid #ccc;
            border-radius: 10px;
            margin-bottom: 20px;
            font-size: 16px;
        }
        .btn {
            width: 100%;
            padding: 12px;
            background-color: #6B4C7A;
            color: white;
            border: none;
            border-radius: 10px;
            font-size: 16px;
            cursor: pointer;
        }
        .link {
            text-align: center;
            margin-top: 20px;
        }
        .link a {
            color: #6B4C7A;
            text-decoration: none;
            font-weight: bold;
        }
    </style>
    <script>
        function toggleCadastro() {
            var tipo = document.getElementById("tipo").value;
            document.getElementById("usuario-fields").style.display = (tipo === "usuario") ? "block" : "none";
            document.getElementById("fornecedor-fields").style.display = (tipo === "fornecedor") ? "block" : "none";
        }
    </script>
</head>
<body>
    <div class="wrapper">
        <div class="header">
            <h1>Veste Bem</h1>
            <div class="logo-placeholder">
                <img src="{{ url_for('static', filename='logo.png') }}" alt="Logo Veste Bem">
            </div>
        </div>
        <h2>Cadastro</h2>
        <form method="POST" enctype="multipart/form-data">
            <label for="tipo">Tipo de cadastro:</label>
            <select id="tipo" name="tipo" onchange="toggleCadastro()" required>
                <option value="">Selecione...</option>
                <option value="usuario">Usuário</option>
                <option value="fornecedor">Fornecedor</option>
            </select>

            <!-- Campos de Usuário -->
            <div id="usuario-fields" style="display:none;">
                <input type="text" name="nome" placeholder="Nome completo">
                <input type="email" name="email" placeholder="E-mail">
                <input type="password" name="senha" placeholder="Senha">
                <input type="password" name="confirmar_senha" placeholder="Confirmar senha">
                <label>Data de nascimento:</label>
                <input type="date" name="data_nascimento">
            </div>

            <!-- Campos de Fornecedor -->
            <div id="fornecedor-fields" style="display:none;">
                <input type="text" name="nome_fornecedor" placeholder="Nome completo do fornecedor">
                <input type="text" name="cnpj" placeholder="CNPJ">
                <input type="text" name="empresa" placeholder="Nome da empresa">
                <input type="email" name="email_fornecedor" placeholder="E-mail">
                <input type="password" name="senha_fornecedor" placeholder="Senha">
                <input type="password" name="confirmar_senha_fornecedor" placeholder="Confirmar senha">
                <label>Anexar documentos da empresa:</label>
                <input type="file" name="documentos" multiple>
            </div>

            <button type="submit" class="btn">Cadastrar</button>
        </form>
        <div class="link">
            <a href="/">Voltar para login</a>
        </div>
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        print(f"E-mail recebido: {email}")
    return render_template_string(LOGIN_TEMPLATE)

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        tipo = request.form['tipo']
        if tipo == 'usuario':
            nome = request.form.get('nome')
            email = request.form.get('email')
            senha = request.form.get('senha')
            confirmar_senha = request.form.get('confirmar_senha')
            data_nascimento = request.form.get('data_nascimento')
            print(f"Novo usuário: {nome}, {email}, {data_nascimento}")
        elif tipo == 'fornecedor':
            nome_fornecedor = request.form.get('nome_fornecedor')
            cnpj = request.form.get('cnpj')
            empresa = request.form.get('empresa')
            email = request.form.get('email_fornecedor')
            senha = request.form.get('senha_fornecedor')
            confirmar_senha = request.form.get('confirmar_senha_fornecedor')
            arquivos = request.files.getlist('documentos')
            print(f"Novo fornecedor: {nome_fornecedor}, {empresa}, {cnpj}, {email}, {len(arquivos)} documento(s) enviado(s)")
        return redirect('/')
    return render_template_string(CADASTRO_TEMPLATE)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
