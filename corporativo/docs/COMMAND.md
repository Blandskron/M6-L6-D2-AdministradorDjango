# Comandos de Django – Flujo Completo del Proyecto RBAC Académico

Este archivo concentra **todos los comandos necesarios**, en el **orden correcto**, para levantar desde cero la aplicación Django orientada a la administración de usuarios, grupos y permisos mediante el sitio administrativo.  
Cada comando está acompañado de una explicación breve y directa, y todo está listo para **copiar y pegar**.

---

## 1️⃣ Creación del entorno virtual

Se crea un entorno virtual para aislar las dependencias del proyecto.

```bash
python -m venv venv
````

Activación del entorno virtual (Windows):

```bash
venv\Scripts\activate
```

---

## 2️⃣ Instalación del framework Django

Se instala Django dentro del entorno virtual activo.

```bash
pip install django
```

Verificación de la instalación:

```bash
django-admin --version
```

---

## 3️⃣ Creación del proyecto Django

Se genera el proyecto principal llamado `corporativo`.

```bash
django-admin startproject corporativo
```

Ingreso al directorio del proyecto:

```bash
cd corporativo
```

---

## 4️⃣ Creación de la aplicación de usuarios

Se crea la aplicación que contendrá la lógica de usuarios, roles y permisos.

```bash
python manage.py startapp usuarios
```

---

## 5️⃣ Verificación de configuración inicial

Se valida que Django reconozca correctamente el proyecto y la aplicación.

```bash
python manage.py check
```

---

## 6️⃣ Generación y aplicación de migraciones

Se generan las migraciones (incluye el modelo Auth) y se aplican a la base de datos.

```bash
python manage.py makemigrations
```

```bash
python manage.py migrate
```

---

## 7️⃣ Creación del superusuario

Se crea un usuario administrador con acceso completo al sitio administrativo.

```bash
python manage.py createsuperuser
```

---

## 8️⃣ Ejecución del comando personalizado de roles

Se crean automáticamente los grupos académicos y se asignan permisos.

```bash
python manage.py create_roles
```

---

## 9️⃣ Ejecución de pruebas automáticas

Se ejecutan las pruebas del modelo de autenticación y asignación de roles.

```bash
python manage.py test
```

---

## 🔟 Inicio del servidor de desarrollo

Se inicia el servidor local de Django.

```bash
python manage.py runserver
```

Acceso al sitio administrativo:

```
http://127.0.0.1:8000/admin/
```
