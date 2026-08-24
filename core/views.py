from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from usuarios.models import Usuario


def registro(request):
    from django.contrib.auth.models import User

    if request.method == 'POST':
        cpf = ''.join(filter(str.isdigit, request.POST.get('cpf', '')))
        nome = request.POST.get('nome', '').strip()
        email = request.POST.get('email', '').strip()
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')

        if password1 != password2:
            messages.error(request, 'As senhas não coincidem.')
            return render(request, 'registro.html', {'cpf': cpf, 'nome': nome, 'email': email})

        if len(cpf) != 11:
            messages.error(request, 'CPF inválido. Deve conter 11 dígitos.')
            return render(request, 'registro.html', {'cpf': cpf, 'nome': nome, 'email': email})

        if User.objects.filter(username=cpf).exists():
            messages.error(request, 'CPF já cadastrado.')
            return render(request, 'registro.html', {'cpf': cpf, 'nome': nome, 'email': email})

        if len(password1) < 6:
            messages.error(request, 'A senha deve ter ao menos 6 caracteres.')
            return render(request, 'registro.html', {'cpf': cpf, 'nome': nome, 'email': email})

        user = User.objects.create_user(username=cpf, email=email, password=password1)
        Usuario.objects.create(cpf=cpf, nome=nome, email=email, telefone='', data_nascimento=None)
        messages.success(request, 'Cadastro realizado com sucesso! Faça login para continuar.')
        return redirect('login')

    return render(request, 'registro.html')


@login_required
def astra(request):
    cpf = request.user.username
    nome = cpf
    try:
        usuario_obj = Usuario.objects.get(cpf=cpf)
        nome = usuario_obj.nome
    except Usuario.DoesNotExist:
        pass
    return render(request, 'astra.html', {'usuario': nome, 'cpf': cpf})


@login_required
def blog(request):
    cpf = request.user.username
    nome = cpf
    try:
        usuario_obj = Usuario.objects.get(cpf=cpf)
        nome = usuario_obj.nome
    except Usuario.DoesNotExist:
        pass
    posts = [
        {
            'titulo': 'Veja a Terra a partir do espaço',
            'categoria': 'Guia do céu',
            'texto': 'Descubra como capturar a beleza do nosso planeta e suas nuvens a partir de uma perspectiva astronômica.',
        },
        {
            'titulo': 'Por que a Lua parece mudar de cor?',
            'categoria': 'Curiosidades',
            'texto': 'Entenda os fenômenos atmosféricos que fazem a lua parecer mais avermelhada em certas noites.',
        },
        {
            'titulo': '3 dicas para começar a observar o céu',
            'categoria': 'Observação',
            'texto': 'Uma introdução prática para quem quer descobrir as constelações e planetas sem complicação.',
        },
    ]
    return render(request, 'blog.html', {'usuario': nome, 'posts': posts, 'cpf': cpf})


@login_required
def historico(request):
    cpf = request.user.username
    nome = cpf
    try:
        usuario_obj = Usuario.objects.get(cpf=cpf)
        nome = usuario_obj.nome
    except Usuario.DoesNotExist:
        pass

    registros = [
        {
            'titulo': 'Eclipse solar de 2024',
            'categoria': 'Eclipse',
            'descricao': 'Registro do trajeto da sombra lunar em uma noite de céu limpo com boa visibilidade da faixa de totalidade.',
            'data': '12 de ago.',
            'detalhe': '89% visível',
            'imagem': 'images/eclipese solar.jpg',
        },
        {
            'titulo': 'Chuva de meteoros de agosto',
            'categoria': 'Meteoros',
            'descricao': 'Observação da passagem dos meteoros com pico máximo e melhor visibilidade no hemisfério sul durante a madrugada.',
            'data': '10 de ago.',
            'detalhe': '142 registros',
            'imagem': 'images/chuva de meteoros.jpg',
        },
        {
            'titulo': 'Eclipse lunar do mês anterior',
            'categoria': 'Lua',
            'descricao': 'Comparativo de tonalidade e duração da penumbra, usado para estudar a dinâmica da transição entre sombra e brilho.',
            'data': '28 de jul.',
            'detalhe': '63 observações',
            'imagem': 'images/Lunar_eclipse_27_July_2018_pillars.jpeg',
        },
    ]

    return render(request, 'historico.html', {'usuario': nome, 'cpf': cpf, 'registros': registros})
