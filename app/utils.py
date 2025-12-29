# app/utils.py
from __future__ import annotations
from pathlib import Path
import base64
import mimetypes

"""Utilidades del proyecto: formateo de moneda y helpers para imágenes estáticas."""

# -------------------- Dinero --------------------

def money_cop(cents: int) -> str:
    """Convierte centavos (int) a una representación tipo pesos colombianos.
    Ejemplo: 359900 -> "$3.599"
    """
    pesos = cents // 1
    return f"${pesos:,}".replace(",", ".")

# -------------------- Imágenes --------------------

# Carpeta de imágenes: preferimos la carpeta pública del frontend
# (.web/public/_static) cuando exista — eso es lo que sirve el dev server.
# Si no existe, caemos a la carpeta interna `app/_static` para compatibilidad.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
WEB_STATIC = PROJECT_ROOT / ".web" / "public" / "_static"
APP_STATIC = Path(__file__).resolve().parent / "_static"
# Escoge la primera ruta existente; si ninguna existe, usa `APP_STATIC` como
# valor por defecto (para no romper llamadas a data_uri() en entornos que
# aún usan app/_static).
STATIC_DIR = WEB_STATIC if WEB_STATIC.exists() else APP_STATIC

def static_url(filename: str) -> str:
    """Construye una URL pública hacia assets/images."""
    safe = filename.replace("\\", "/").lstrip("/")
    # Si ya viene con prefijo "images/", lo respetamos.
    if safe.startswith("images/"):
        return f"/{safe}"
    # En cualquier otro caso asumimos que está en assets/images
    return f"/images/{safe}"


def data_uri(filename: str) -> str:
    """Retorna un data:URI leyendo los bytes originales (sin recomprimir)."""
    # Intentamos varias ubicaciones: la carpeta pública (si existe) y la
    # carpeta interna del paquete. Esto hace que el código siga funcionando
    # si mueves los assets a `.web/public/_static` o si todavía los tienes en
    # `app/_static`.
    candidates = [WEB_STATIC, APP_STATIC]
    found = None
    for base in candidates:
        candidate = base / filename
        if candidate.exists():
            found = candidate
            break
    if not found:
        checked = ", ".join(str(p) for p in candidates)
        raise FileNotFoundError(f"No existe '{filename}' en ninguna de: {checked}")
    mime, _ = mimetypes.guess_type(str(found))
    mime = mime or "application/octet-stream"
    raw = found.read_bytes()
    b64 = base64.b64encode(raw).decode("ascii")
    return f"data:{mime};base64,{b64}"

# Catálogo de imágenes por nombre lógico (opcional)
IMAGES = {
    "logo": "logo_marak.png",
    "aurora": "logo_marak.png",
    "halo": "logo_marak.jpg",
    "luna": "logo_marak.jpg",
    "whatsapp": "whatsapp.png",
    "cadena_esmeralda": "cadena_esmeralda.png",
    "cadena_oro1": "cadeana_oro1.jpeg",
    "cadena_oro2": "cadena_oro2.jpeg",

}

def img_src(name_or_file: str, embed: bool = False) -> str:
    """Obtiene la 'src' para rx.image.
    - embed=False: ruta estática (recomendado).
    - embed=True : data:URI embebido (usa data_uri).
    """
    filename = IMAGES.get(name_or_file, name_or_file)
    return data_uri(filename) if embed else static_url(filename)