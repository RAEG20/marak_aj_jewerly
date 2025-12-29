# app/models.py
from dataclasses import dataclass
from typing import List
import reflex as rx


@dataclass
class Product:
    id: str
    name: str
    price_cents: int
    category: str
    photo: str
     # URL o ruta a _static

# Semilla mínima (cámbiar fotos en app/_static/)
SEED: List[Product] = [
    # Guardamos solo el nombre de archivo; `products.py` usará `img_src()` para formar la URL.
    Product("r001", "Cadena Oro2", 359900, "anillos", "cadena_oro2.jpeg"),
    Product("e101", "Cadena Esmeralda", 299900, "cadena", "cadena_esmeralda.png"),
    Product("n501", "Cadena Oro1", 429900, "collares", "cadena_oro1.jpeg"),
]
 

