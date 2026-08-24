from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('registro/', views.registro, name='registro'),
    path('astra/', views.astra, name='astra'),
    path('blog/', views.blog, name='blog'),
    path('historico/', views.historico, name='historico'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
]
