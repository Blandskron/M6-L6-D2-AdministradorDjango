# usuarios/management/commands/create_roles.py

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
