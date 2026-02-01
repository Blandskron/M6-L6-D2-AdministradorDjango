# usuarios/tests.py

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
