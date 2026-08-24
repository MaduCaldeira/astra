from django.urls import path
from . import views

app_name = 'usuarios'

urlpatterns = [
    path('usuarios/', views.usuario_list, name='list'),
    path('usuarios/novo/', views.usuario_create, name='create'),
    path('usuarios/<str:cpf>/', views.usuario_detail, name='detail'),
    path('usuarios/<str:cpf>/editar/', views.usuario_update, name='update'),
    path('usuarios/<str:cpf>/deletar/', views.usuario_delete, name='delete'),
]
