from django.db import models
from django.core.validators import RegexValidator


class Usuario(models.Model):
    """
    Usuario com CPF como chave primária.
    CPF armazenado como string no formato apenas números (11 dígitos).
    """
    cpf_validator = RegexValidator(r'^\d{11}$', 'CPF deve conter 11 dígitos numéricos.')

    cpf = models.CharField(max_length=11, primary_key=True, validators=[cpf_validator])
    nome = models.CharField(max_length=150)
    email = models.EmailField(blank=True, null=True)
    telefone = models.CharField(max_length=20, blank=True, null=True)
    data_nascimento = models.DateField(blank=True, null=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-criado_em']

    def __str__(self):
        return f"{self.nome} ({self.cpf})"
