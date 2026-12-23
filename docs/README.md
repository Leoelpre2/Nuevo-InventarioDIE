# InventarioDIE

Sistema web de inventario para consultar artículos, revisar usuarios y administrar
el acceso. Está construido con Django; sus vistas usan plantillas HTML, CSS y
JavaScript del directorio `frontend`.

## Backend

Requiere Python y las dependencias indicadas en `backend/requirements.txt`.

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
$env:USE_SQLITE = "True"
python manage.py migrate
python manage.py runserver
```

En macOS o Linux, activa el entorno con `source .venv/bin/activate` y configura
SQLite con `export USE_SQLITE=True` antes de ejecutar las migraciones.

## Frontend

El frontend se sirve junto con el backend Django; no necesita un servidor ni
instalación de paquetes aparte. Con `runserver` en ejecución, abre
`http://127.0.0.1:8000/`.
