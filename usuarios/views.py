from django.contrib import auth, messages
from django.contrib.auth.models import User
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .forms import CadastroForms


def login(request):
    if request.user.is_authenticated:
        return redirect('lista_tarefas')

    proximo = request.POST.get('next') or request.GET.get('next') or ''

    if request.method == 'POST':
        # o "usuario" do sistema e o proprio e-mail informado no cadastro
        username = request.POST.get('username', '').strip().lower()
        password = request.POST.get('password', '')
        user = auth.authenticate(request, username=username, password=password)

        if user is not None:
            auth.login(request, user)
            if not request.POST.get('lembrar'):
                request.session.set_expiry(0)  # expira ao fechar o navegador
            destino_seguro = url_has_allowed_host_and_scheme(
                proximo, allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            )
            return redirect(proximo if proximo and destino_seguro else 'lista_tarefas')

        messages.error(request, 'E-mail ou senha inválidos.')

    return render(request, 'usuarios/login.html', {'next': proximo})


def cadastro(request):
    if request.user.is_authenticated:
        return redirect('lista_tarefas')

    if request.method == 'POST':
        form = CadastroForms(request.POST)
        if form.is_valid():
            dados = form.cleaned_data
            User.objects.create_user(   # create_user criptografa a senha
                username=dados['email'],
                email=dados['email'],
                first_name=dados['nome'],
                password=dados['senha'],
            )
            messages.success(request, 'Conta criada com sucesso! Faça login para continuar.')
            return redirect('login')
    else:
        form = CadastroForms()

    return render(request, 'usuarios/cadastro.html', {'form': form})


@require_POST
def logout(request):
    auth.logout(request)
    messages.success(request, 'Você saiu do sistema.')
    return redirect('login')
