# InventarioDIE

Aplicación web sencilla con Django para inicio de sesión, registro y consulta
de usuarios. La estructura separa el backend Django de las plantillas y recursos
del frontend; Django utiliza el patrón MVT y PostgreSQL como base de datos.

## Estructura

```text
InventarioDIE/
├── backend/
│   ├── accounts/       # Aplicación, lógica, formularios y pruebas
│   ├── config/         # Configuración del proyecto Django
│   ├── manage.py
│   ├── requirements.txt
│   └── .env.example
└── frontend/
    ├── static/         # CSS y recursos estáticos
    └── templates/      # Plantillas HTML
```

## Funcionalidades

- Inicio de sesión y registro de usuarios.
- Pantalla principal con mensaje de bienvenida y menú.
- Vista **Revisar usuarios** con tabla de usuarios registrados.

## Requisitos

- Python 3.14 o compatible.
- PostgreSQL.

## Instalación y ejecución

Desde la carpeta del proyecto:

1. Crea y activa un entorno virtual.
2. Entra a `backend`:
   ```bash
   cd backend
   ```
3. Instala las dependencias:
   ```bash
   python -m pip install -r requirements.txt
   ```
4. Crea la base de datos y configura la conexión (ver el tutorial de abajo).
5. Aplica las migraciones y ejecuta el servidor:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

Abre `http://127.0.0.1:8000/` en el navegador.

### Tutorial: PostgreSQL, migraciones y servidor

Estos pasos asumen que PostgreSQL está instalado y que estás en la carpeta
`backend` con el entorno virtual activado. En Windows, ejecuta los comandos de
PowerShell en la misma ventana para conservar las variables de entorno.

1. **Crea la base de datos.** Puedes hacerlo desde pgAdmin: conéctate al servidor,
   haz clic derecho en **Databases** → **Create** → **Database...**, escribe
   `inventario_die` como nombre y guarda.

   Como alternativa, si tienes `psql` disponible en PowerShell:
   ```powershell
   psql -U postgres -h 127.0.0.1 -p 5432 -c "CREATE DATABASE inventario_die;"
   ```
   Si tu usuario de PostgreSQL no es `postgres`, reemplázalo en el comando.

2. **Configura las variables de conexión.** Abre `backend/.env.example` como
   referencia. Ese archivo es una plantilla: Django no lo carga automáticamente.
   En la misma ventana de PowerShell, establece las variables con los datos de
   tu servidor (reemplaza la contraseña por la que configuraste en PostgreSQL):
   ```powershell
   $env:POSTGRES_DB = "inventario_die"
   $env:POSTGRES_USER = "postgres"
   $env:POSTGRES_PASSWORD = "tu_contraseña_de_postgres"
   $env:POSTGRES_HOST = "127.0.0.1"
   $env:POSTGRES_PORT = "5432"
   $env:DJANGO_DEBUG = "True"
   ```
   Si PostgreSQL usa otro host, puerto o usuario, actualiza el valor
   correspondiente. Estas variables duran mientras mantengas abierta esa
   ventana de PowerShell.

3. **Aplica las migraciones.** Esto crea en PostgreSQL las tablas que Django
   necesita para usuarios, contraseñas y sesiones:
   ```powershell
   python manage.py migrate
   ```
   Al finalizar, deberías ver mensajes `OK` para las migraciones.

4. **Inicia el servidor de desarrollo:**
   ```powershell
   python manage.py runserver
   ```
   Mantén abierta la terminal mientras uses la aplicación y visita
   `http://127.0.0.1:8000/`. Para detener el servidor, presiona `Ctrl+C`.

Si aparece un error de conexión, confirma que el servicio de PostgreSQL esté
iniciado y que el nombre de la base, usuario, contraseña, host y puerto coincidan.

## Uso

Regístrate, inicia sesión y abre **Revisar usuarios** desde el menú principal.
