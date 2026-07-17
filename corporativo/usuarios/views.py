# usuarios/views.py

from django.contrib.auth.decorators import login_required, permission_required
from django.http import JsonResponse
from django.contrib.auth.models import User
from django.core.exceptions import PermissionDenied


def inicio(request):
    """Expone las rutas educativas principales sin revelar datos privados."""
    return JsonResponse({
        "proyecto": "Administración de usuarios y permisos con Django Auth",
        "admin": request.build_absolute_uri('/admin/'),
        "perfil_autenticado": request.build_absolute_uri('/usuarios/perfil/'),
        "listado_con_permiso": request.build_absolute_uri('/usuarios/listado/'),
        "area_docente": request.build_absolute_uri('/usuarios/docente/'),
    })


@login_required
def perfil(request):
    # Información básica del usuario autenticado
    return JsonResponse({
        "usuario": request.user.username,
        "roles": list(request.user.groups.values_list('name', flat=True)),
        "staff": request.user.is_staff,
    })


@permission_required('auth.view_user', raise_exception=True)
def listar_usuarios(request):
    # Vista protegida por permiso
    data = User.objects.all().values(
        'id',
        'username',
        'email',
        'is_active'
    )
    return JsonResponse(list(data), safe=False)


@login_required
def area_docente(request):
    # Restricción manual por rol
    if not request.user.groups.filter(name='Docente').exists():
        raise PermissionDenied
    return JsonResponse({"status": "Acceso docente concedido"})
