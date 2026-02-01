Plataforma Académica con Control de Acceso Basado en Roles (RBAC)

Este proyecto implementa una aplicación Django centrada en el uso del **sitio administrativo** y el **modelo Auth nativo** para la gestión de usuarios, grupos y permisos.  
El objetivo es trabajar de forma práctica la administración de accesos mediante roles, utilizando únicamente las herramientas que provee el framework, sin modelos personalizados ni librerías externas.

El sistema está pensado como base académica y formativa, pero sigue un enfoque realista que puede extenderse fácilmente a contextos corporativos o institucionales.

---

La aplicación se apoya en los siguientes pilares:

- Modelo Auth de Django como núcleo de seguridad
- Sitio administrativo para la operación completa del sistema
- Grupos utilizados como roles (Administrador, Docente, Estudiante)
- Permisos asignados por grupo y por usuario
- Restricción de acceso a vistas según permisos y roles
- Pruebas básicas de autenticación y autorización

---

Estructura relevante del proyecto:

corporativo/  
├── corporativo/  
│   └── urls.py  
├── usuarios/  
│   ├── admin.py  
│   ├── views.py  
│   ├── urls.py  
│   ├── tests.py  
│   └── management/commands/create_roles.py  
├── db.sqlite3  
└── manage.py  

---

Roles definidos en el sistema:

Administrador  
Cuenta con control total sobre usuarios, grupos y permisos.  
Gestiona el sistema desde el panel administrativo.

Docente  
Tiene permisos para visualizar y modificar usuarios según las reglas definidas.  
Accede a funcionalidades restringidas por rol.

Estudiante  
Rol con acceso limitado, enfocado principalmente en visualización.

Estos roles se crean automáticamente mediante el comando personalizado `create_roles`.
