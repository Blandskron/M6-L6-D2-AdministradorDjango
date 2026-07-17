# Plataforma académica: administración de usuarios y permisos

Proyecto educativo que demuestra el sitio administrativo y el modelo Auth
incluidos en Django. Permite administrar usuarios, grupos y permisos sin
modelos de autenticación personalizados ni dependencias innecesarias.

## Inicio con Docker

El único requisito es Docker Desktop:

```bash
docker compose up --build
```

Luego visite:

- Inicio y rutas demostrativas: <http://localhost:8000/>
- Sitio administrativo: <http://localhost:8000/admin/>

Credenciales educativas creadas automáticamente:

- Usuario: `admin`
- Contraseña: `Admin12345!`

La base SQLite se conserva en el volumen `django_data`. El `entrypoint.sh`
aplica migraciones, configura los grupos, crea el superusuario solo cuando no
existe y levanta el servidor. Por ello, reiniciar el contenedor es seguro.

## Qué se puede demostrar

En `/admin/` un superusuario puede crear, editar, activar o desactivar usuarios;
asignarlos a grupos; otorgar permisos individuales; y administrar los permisos
de cada grupo. Un visitante anónimo es enviado al formulario de acceso y solo
los usuarios con `is_staff=True` pueden entrar al sitio administrativo.

El comando `create_roles` crea o sincroniza estos grupos:

- `Administrador`: administra usuarios y grupos.
- `Docente`: puede ver y modificar usuarios.
- `Estudiante`: puede ver usuarios.

Las rutas educativas permiten probar Auth y el manejo de errores:

- `/usuarios/perfil/`: requiere inicio de sesión.
- `/usuarios/listado/`: requiere el permiso `auth.view_user`; responde 403 si
  el usuario autenticado no lo posee.
- `/usuarios/docente/`: requiere pertenecer al grupo `Docente`; responde 403
  en caso contrario.

Para que un usuario común acceda al admin se debe marcar `Es staff` y asignar
los permisos apropiados. Pertenecer a un grupo no activa `is_staff`
automáticamente; son conceptos distintos del modelo Auth.

## Ejecución local opcional

Desde la raíz del repositorio:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
cd corporativo
python manage.py migrate
python manage.py create_roles
python manage.py create_admin
python manage.py runserver
```

También se puede crear otro superusuario de forma interactiva con
`python manage.py createsuperuser`.

## Verificación

```bash
cd corporativo
python manage.py check
python manage.py migrate
python manage.py test
cd ..
docker compose config
docker compose build
docker compose up
```

El proyecto usa Django 5.2 LTS y SQLite. Las pruebas cubren autenticación,
restricción del admin, acceso por grupo, errores 403, permisos y la idempotencia
de los comandos de inicialización.
