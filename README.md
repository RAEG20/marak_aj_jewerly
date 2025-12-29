# Demo: Catálogo de Joyería (Reflex)

Pequeña aplicación demo construida con Reflex que muestra una landing page y una colección de productos.

Descripción

- Objetivo: presentar una interfaz estática de catálogo para una marca de joyería (tarjetas de producto con foto, nombre y precio formateado).
- No incluye pasarela de pagos ni persistencia externa; los productos proceden de una lista semilla en memoria (`app/models.py`).

Dependencias

- Python 3.11+
- `reflex==0.8.11` (ver `requirements.txt`)

Instalación (local)

1. Crear y activar un entorno virtual (ejemplo Windows PowerShell):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```

2. Instalar dependencias:

```powershell
pip install -r requirements.txt
```

Ejecución

- Si tienes la CLI de Reflex instalada, puedes iniciar la app desde la raíz del proyecto con:

```powershell
reflex run
```

- Alternativamente, revisa la documentación de Reflex para el comando correcto de arranque según la versión instalada.

Notas de desarrollo

- Asegúrate de añadir imágenes en `app/_static/` con los nombres referenciados en `app/models.py` (`aurora.jpg`, `halo.jpg`, `luna.jpg`) o actualiza las rutas en `SEED`.
- La función `money_cop()` está en `app/utils.py` y convierte centavos a string tipo pesos (ej. `359900 -> "$359.900"`).

Assets estáticos

- Para que las imágenes se sirvan correctamente durante el desarrollo con Reflex/Vite, colócalas en la carpeta pública del frontend: `.web/public/_static/`.
- Ejemplo (PowerShell) para copiar todo el contenido de `app/_static` a la carpeta pública:

```powershell
New-Item -ItemType Directory -Path .\.web\public\_static -Force
Copy-Item -Path .\app\_static\* -Destination .\.web\public\_static\ -Recurse -Force
```

- Después de copiar los assets, reinicia el servidor dev (`reflex run`) y recarga el navegador. Si la URL de la imagen es `/_static/logo_marak.png` y el servidor sirve correctamente los estáticos, la imagen se cargará con HTTP 200.

- Alternativa (rápida para demos): usar `img_src(..., embed=True)` para incrustar la imagen como data:URI y evitar depender del servidor de archivos estáticos (no recomendado en producción porque aumenta el tamaño del HTML).

Siguientes pasos sugeridos

- Añadir README con instrucciones más detalladas según tu flujo de desarrollo.
- Añadir pruebas unitarias y un sencillo smoke test que compruebe que las páginas se registran sin excepciones.
- (Opcional) Persistencia con SQLite/TinyDB y una interfaz de administración para CRUD de productos.

Ejecutar el smoke test

Hemos añadido un pequeño `scripts/smoke_test.py` que valida dos cosas básicas:

- Que `import app` funciona (es decir, las páginas se registran sin excepciones).
- Que las rutas `/` y `/_static/logo_marak.png` responden con HTTP 200.

Cómo ejecutarlo (PowerShell):

```powershell
# Asegúrate de tener el servidor dev en ejecución (en otra terminal):
reflex run

# En una nueva terminal (desde la raíz del proyecto) ejecuta el smoke test:
python .\scripts\smoke_test.py
```

Salida esperada:
- `IMPORT: OK` — la importación de `app` fue correcta.
- Una línea para cada URL indicando `200 OK` y el Content-Type.
- `SMOKE TEST: PASSED` al final si todo está bien.

Si alguna comprobación falla verás `SMOKE TEST: FAILED` y un código de salida distinto de 0 (útil para CI).
