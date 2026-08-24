from django.shortcuts import render, get_object_or_404, redirect
from .models import Usuario
from .forms import UsuarioForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required


def usuario_list(request):
    usuarios = Usuario.objects.all()
    return render(request, 'usuarios/list.html', {'usuarios': usuarios})


def usuario_detail(request, cpf):
    usuario = get_object_or_404(Usuario, cpf=cpf)
    return render(request, 'usuarios/detail.html', {'usuario': usuario})


def usuario_create(request):
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Usuário criado com sucesso.')
            return redirect('usuarios:list')
    else:
        form = UsuarioForm()
    return render(request, 'usuarios/form.html', {'form': form, 'action': 'Criar'})


@login_required
def usuario_update(request, cpf):
    if str(request.user.username) != cpf:
        messages.error(request, 'Você só pode editar sua própria conta.')
        return redirect('usuarios:detail', cpf=request.user.username)

    usuario = get_object_or_404(Usuario, cpf=cpf)
    if request.method == 'POST':
        form = UsuarioForm(request.POST, instance=usuario)
        if form.is_valid():
            form.save()
            messages.success(request, 'Usuário atualizado com sucesso.')
            return redirect('usuarios:detail', cpf=usuario.cpf)
    else:
        form = UsuarioForm(instance=usuario)
    return render(request, 'usuarios/form.html', {'form': form, 'action': 'Editar'})


@login_required
def usuario_delete(request, cpf):
    if str(request.user.username) != cpf:
        messages.error(request, 'Você só pode deletar sua própria conta.')
        return redirect('usuarios:detail', cpf=request.user.username)

    usuario = get_object_or_404(Usuario, cpf=cpf)
    if request.method == 'POST':
        usuario.delete()
        request.user.delete()
        messages.success(request, 'Sua conta foi removida.')
        return redirect('login')
    return render(request, 'usuarios/confirm_delete.html', {'usuario': usuario})
