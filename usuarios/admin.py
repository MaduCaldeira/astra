from django.contrib import admin
from .models import Usuario


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ('cpf', 'nome', 'email', 'telefone', 'criado_em')
    search_fields = ('cpf', 'nome', 'email')
    ordering = ('-criado_em',)
