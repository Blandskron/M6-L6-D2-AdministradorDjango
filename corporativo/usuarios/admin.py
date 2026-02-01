# usuarios/admin.py

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User, Group


class CustomUserAdmin(UserAdmin):
    # Campos visibles en el listado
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

    # Búsqueda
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
