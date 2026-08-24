from django import forms
from django.contrib.auth.models import User
from .models import Usuario
from django.core.exceptions import ValidationError


class UsuarioForm(forms.ModelForm):
    password1 = forms.CharField(
        label='Senha',
        widget=forms.PasswordInput,
        required=False,
        help_text='Use pelo menos 6 caracteres.',
    )
    password2 = forms.CharField(
        label='Confirmar senha',
        widget=forms.PasswordInput,
        required=False,
    )

    class Meta:
        model = Usuario
        fields = ['cpf', 'nome', 'email', 'telefone', 'data_nascimento']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            self.fields['cpf'].disabled = True
            self.fields['password1'].required = False
            self.fields['password2'].required = False

    def clean_cpf(self):
        cpf = self.cleaned_data.get('cpf')
        cpf = ''.join(filter(str.isdigit, cpf))
        if len(cpf) != 11:
            raise ValidationError('CPF inválido. Deve conter 11 dígitos.')
        if not self.instance.pk and Usuario.objects.filter(cpf=cpf).exists():
            raise ValidationError('CPF já cadastrado.')
        return cpf

    def clean_password2(self):
        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')
        if not self.instance.pk and not password1:
            raise ValidationError('Senha é obrigatória para novo cadastro.')
        if password1 and password1 != password2:
            raise ValidationError('As senhas não coincidem.')
        if password1 and len(password1) < 6:
            raise ValidationError('A senha deve ter ao menos 6 caracteres.')
        return password2

    def save(self, commit=True):
        usuario = super().save(commit=False)
        cpf = self.cleaned_data.get('cpf')
        email = self.cleaned_data.get('email') or ''
        password = self.cleaned_data.get('password1')

        if commit:
            usuario.save()
            user, created = User.objects.get_or_create(username=cpf, defaults={'email': email})
            if user.email != email:
                user.email = email
            if password:
                user.set_password(password)
            elif created:
                user.set_unusable_password()
            user.save()
        return usuario
