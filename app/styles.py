import reflex as rx

PRIMARY = "#1C90EF"
ACCENT  = "#68789D"
# Color para textos secundarios sobre fondos claros (legible en tarjetas blancas)
MUTED   = "#000000"
LIGHT_BORDER = "#04c4eb" 

def global_styles():
    return {
        "body": {
            "backgroundColor": ACCENT,
            
            "color": "white",

            "fontFamily": "Inter, system-ui, -apple-system, Segoe UI, Roboto, Arial, sans-serif",
        }
    }

def container(*children, **props):
    """Contenedor central con ancho máximo cómodo."""
    return rx.container(
        *children,
        **({"max_w": "1000px", "px": "6", "py": "8"} | props),
    )