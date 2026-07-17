# usuarios/tests.py

from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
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

    def test_usuario_anonimo_es_redirigido_al_login(self):
        response = self.client.get(reverse('perfil'))
        self.assertRedirects(
            response,
            f"/admin/login/?next={reverse('perfil')}",
            fetch_redirect_response=False,
        )

    def test_estudiante_sin_permiso_recibe_error_403(self):
        self.client.force_login(self.estudiante)
        response = self.client.get(reverse('listar_usuarios'))
        self.assertEqual(response.status_code, 403)

    def test_docente_accede_a_su_area(self):
        self.client.force_login(self.docente)
        response = self.client.get(reverse('area_docente'))
        self.assertEqual(response.status_code, 200)


class ComandosYAdministracionTest(TestCase):
    def test_create_roles_es_idempotente_y_asigna_permisos(self):
        call_command('create_roles', verbosity=0)
        call_command('create_roles', verbosity=0)
        administrador = Group.objects.get(name='Administrador')
        self.assertTrue(administrador.permissions.filter(codename='change_user').exists())
        self.assertTrue(administrador.permissions.filter(codename='change_group').exists())
        self.assertEqual(Group.objects.filter(name='Administrador').count(), 1)

    def test_create_admin_es_idempotente(self):
        call_command('create_admin', verbosity=0)
        call_command('create_admin', verbosity=0)
        admin = User.objects.get(username='admin')
        self.assertTrue(admin.is_staff)
        self.assertTrue(admin.is_superuser)
        self.assertTrue(admin.check_password('Admin12345!'))
        self.assertEqual(User.objects.filter(username='admin').count(), 1)

    def test_admin_restringe_anonimos_y_permite_superusuario(self):
        response = self.client.get(reverse('admin:index'))
        self.assertEqual(response.status_code, 302)

        admin = User.objects.create_superuser('root', 'root@example.com', 'ClaveSegura123!')
        self.client.force_login(admin)
        response = self.client.get(reverse('admin:index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Gestión de Usuarios, Roles y Permisos')
