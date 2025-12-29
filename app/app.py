import reflex as rx

# IMPORTA tus páginas para que se registren las rutas (@rx.page)
# (Con esto Reflex detecta index() como página)
from . import index  # noqa: F401
from . import products  # noqa: F401  (importar para registrar la página /products)
from . import cart  # noqa: F401 (importar para registrar el State del carrito)
from . import styles  # noqa: F401 (importar para aplicar estilos globales)
from . import recomendaciones  # noqa: F401 (importar para registrar la página /recomendaciones)
from . import contact

app = rx.App(
    # Estilos globales para TODAS las páginas (sí admite "body")
    style=styles.global_styles(),
    # Tema para componentes (botones, etc.)
    theme=rx.theme(
        appearance="light",        # o "dark"
        has_background=False,
        
        radius="large",
        accent_color="cyan",  
        
        
            # cambia el azul por tu acento (indigo, violet, amber, etc.)
    ),
)
