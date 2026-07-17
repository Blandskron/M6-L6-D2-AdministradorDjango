# usuarios/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('usuarios/perfil/', views.perfil, name='perfil'),
    path('usuarios/listado/', views.listar_usuarios, name='listar_usuarios'),
    path('usuarios/docente/', views.area_docente, name='area_docente'),
]
