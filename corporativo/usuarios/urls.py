# usuarios/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('perfil/', views.perfil),
    path('usuarios/', views.listar_usuarios),
    path('docente/', views.area_docente),
]
