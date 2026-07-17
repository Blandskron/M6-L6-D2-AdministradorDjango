# usuarios/management/commands/create_roles.py

from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission, User
from django.contrib.contenttypes.models import ContentType


class Command(BaseCommand):
    help = 'Crea roles académicos y asigna permisos'

    def handle(self, *args, **options):
        user_type = ContentType.objects.get_for_model(User)
        group_type = ContentType.objects.get_for_model(Group)
        roles = {
            'Administrador': Permission.objects.filter(
                content_type__in=(user_type, group_type),
            ),
            'Docente': Permission.objects.filter(
                content_type=user_type,
                codename__in=('view_user', 'change_user'),
            ),
            'Estudiante': Permission.objects.filter(
                content_type=user_type,
                codename='view_user',
            ),
        }

        for role, permissions in roles.items():
            group, created = Group.objects.get_or_create(name=role)
            group.permissions.set(permissions)
            action = 'creado' if created else 'actualizado'
            self.stdout.write(f'Grupo {role} {action}.')

        self.stdout.write(self.style.SUCCESS('Roles y permisos configurados.'))
