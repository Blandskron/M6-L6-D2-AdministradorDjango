# Plataforma Académica con Control de Acceso Basado en Roles (RBAC) – Código Base

Este archivo reúne **todo el código necesario** para implementar una aplicación Django que utiliza el **sitio administrativo** y el **modelo Auth nativo** para la gestión de usuarios, grupos (roles) y permisos.  
El enfoque está puesto en la **operación real del admin**, el control de acceso y la validación práctica del modelo de seguridad de Django.

Todo el contenido está **listo para copiar y pegar**, organizado por archivo, y alineado estrictamente con el uso de Django sin componentes innecesarios.

---

## usuarios/admin.py

Personalización del sitio administrativo para mejorar la gestión de usuarios, roles y permisos desde el panel de Django.

```python
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User, Group


class CustomUserAdmin(UserAdmin):
    # Campos visibles en el listado de usuarios
    list_display = (
        'username',
        'email',
        'is_staff',
        'is_active',
    )

    # Filtros laterales
    list_filter = (
        'is_staff',
        'is_superuser',
        'is_active',
        'groups',
    )

    # Campos de búsqueda
    search_fields = ('username', 'email')

    # Orden por defecto
    ordering = ('username',)

    # Organización de formularios
    fieldsets = (
        ('Credenciales', {
            'fields': ('username', 'password')
        }),
        ('Información personal', {
            'fields': ('first_name', 'last_name', 'email')
        }),
        ('Roles y permisos', {
            'fields': (
                'is_active',
                'is_staff',
                'is_superuser',
                'groups',
                'user_permissions',
            )
        }),
        ('Fechas del sistema', {
            'fields': ('last_login', 'date_joined')
        }),
    )

    # Campos de solo lectura
    readonly_fields = ('last_login', 'date_joined')


# Reemplazo del admin por defecto
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)

# Textos del panel administrativo
admin.site.site_header = "Administración Académica"
admin.site.site_title = "Panel Académico"
admin.site.index_title = "Gestión de Usuarios, Roles y Permisos"
````

---

## usuarios/management/commands/create_roles.py

Comando personalizado para crear roles académicos (grupos) y asignar permisos sobre el modelo `User`.

```python
from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission, User
from django.contrib.contenttypes.models import ContentType


class Command(BaseCommand):
    help = 'Crea roles académicos y asigna permisos'

    def handle(self, *args, **options):
        roles = {
            'Administrador': [
                'add_user',
                'change_user',
                'delete_user',
                'view_user',
            ],
            'Docente': [
                'view_user',
                'change_user',
            ],
            'Estudiante': [
                'view_user',
            ],
        }

        content_type = ContentType.objects.get_for_model(User)

        for role, perms in roles.items():
            group, _ = Group.objects.get_or_create(name=role)
            for codename in perms:
                permission = Permission.objects.get(
                    codename=codename,
                    content_type=content_type
                )
                group.permissions.add(permission)
```

---

## usuarios/views.py

Vistas protegidas para probar autenticación, permisos y control de acceso basado en roles.

```python
from django.contrib.auth.decorators import login_required, permission_required
from django.http import JsonResponse
from django.contrib.auth.models import User
from django.core.exceptions import PermissionDenied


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
```

---

## usuarios/urls.py

Rutas de la aplicación de usuarios para pruebas de acceso y permisos.

```python
from django.urls import path
from . import views

urlpatterns = [
    path('perfil/', views.perfil),
    path('usuarios/', views.listar_usuarios),
    path('docente/', views.area_docente),
]
```

---

## usuarios/tests.py

Pruebas básicas del modelo Auth y asignación de roles.

```python
from django.test import TestCase
from django.contrib.auth.models import User, Group


class AuthRBACCTest(TestCase):

    def setUp(self):
        self.estudiante = User.objects.create_user(
            username='alumno',
            password='1234'
        )

        self.docente = User.objects.create_user(
            username='profesor',
            password='1234'
        )

        grupo_estudiante = Group.objects.create(name='Estudiante')
        grupo_docente = Group.objects.create(name='Docente')

        self.estudiante.groups.add(grupo_estudiante)
        self.docente.groups.add(grupo_docente)

    def test_login_estudiante(self):
        login = self.client.login(username='alumno', password='1234')
        self.assertTrue(login)

    def test_rol_docente(self):
        self.assertTrue(
            self.docente.groups.filter(name='Docente').exists()
        )
```

---

## corporativo/urls.py

Enrutamiento principal del proyecto: admin y aplicación de usuarios.

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('usuarios/', include('usuarios.urls')),
]
```

---

## settings.py (solo lo necesario)

Configuración mínima requerida para que la aplicación funcione correctamente.

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'usuarios',
]

LOGIN_URL = '/admin/login/'
