# app/index.py
import reflex as rx
from . import styles
from .cart import CartState
from .utils import img_src
from .utils import img_src 
#from .products import product_card, SEED
from .barra import navbar, whatsapp_sticker


@rx.page(route="/", title="MARAK AJ — Inicio")
def index() -> rx.Component:
    return rx.box(
        navbar(),
        hero(),
        whatsapp_sticker(),
        features(),
        footer(),
        style=styles.global_styles(),
        bg="#094065",
        min_height="100vh",
    )


# --- Secciones reutilizables ---

#def products_carousel() -> rx.Component:
    """
    Muestra un carrusel con todos los productos disponibles en SEED.
    """
    return rx.box(
        rx.hstack(
            rx.foreach(
                SEED, # 🎯 Itera sobre la lista completa de productos SEED
                lambda p: product_card(p), # 🎯 Usa una función de tarjeta adaptada
            ),
            spacing="4",
        ),
        overflow_x="auto", # Permite el desplazamiento horizontal (el efecto carrusel)
        padding_y="16px",
        padding_x="24px",
        width="100%",
    )







def navbar() -> rx.Component:
    """Barra superior con branding, navegación y acceso al carrito."""
    # badge visible solo si hay items
  #  count = CartState.item_count()
    # Mostrar badge reactivamente usando rx.cond para una condición Var.
 #   cart_badge = rx.cond(
   #     count > 0,
  #      rx.badge(count, color_scheme="red", border_radius="full", font_size="10px", padding_x="6px"),
 #       rx.fragment(),
  #   )

    return rx.hstack(
        rx.image(src=img_src("logo"), width="70px", height="60px", position="centered",padding_top="10px"),
        rx.text("MARAK AJ", weight="bold", size="6", letter_spacing="0.08em", paddding_button="2px"),
        rx.spacer(),
        rx.link(rx.button("Colección"), href="/products"),
        rx.link(rx.hstack(rx.text("🛒"),), size="7", href="/cart"),
        rx.link(rx.button("Contacto"), href="/contact"),
        padding_y="6px",
        padding_x=["16px", "24px", "32px"],
        position="sticky",
        top="0",
        z_index="10",
        bg="white",
        width="100%",
        border_bottom="6px solid #eee",
        border_top="5px solid #094065", 
        
        border_style="bold",
        align="center",
        
      
    )

def hero() -> rx.Component:
    return styles.container(
        rx.vstack(
            rx.heading("💎Una experiencia de lujo artesanal,  creada para ti.", size="9", text_align="center", color="white"),
            rx.text(
                "Piezas únicas en oro y plata diseñadas con precisión, brillo auténtico y alma hecha a mano.",
                size="4",
                font="bold",
                color=styles.MUTED,
                wrap="wrap",
                text_align="center",
                max_width="800px",
            ),
            rx.hstack(
                rx.link(rx.button("Explorar colección", size="3"), href="/products"),
                rx.link(rx.button("Ver piezas" , color="white", variant="soft", size="3"), href="/products"),
                spacing="3",
                justify="center",
                wrap="wrap",
                
                
                
             
            ),
            spacing="5",
            padding_y=["36px", "56px"],
            align="center",
            width="100%",
        )
        
    )

def features() -> rx.Component:
    def card(title: str, desc: str, icon: str = "💠") -> rx.Component:
        return rx.box(
            # Icono grande arriba
            rx.text(icon, font_size="32px", text_align="center", padding_bottom="6px"),
            rx.heading(title, size="5", text_align="center"),
            rx.text(desc, color=styles.MUTED, text_align="center"),
            padding="18px",
            border="1px solid #eee",
            border_radius="12px",
            bg="white",
            box_shadow="0 6px 18px rgba(2,6,23,0.06)",
            height="100%",
          
           
        )

    cards = [
        card("Materiales certificados", "Oro, plata y piedras nobles con trazabilidad.", "🔒"),
        card("Acabado artesanal", "Pulido espejo y perfección pieza a pieza.", "✨"),
        card("Guía Personal", "Flujo de compra seguro.", "⭐"),
    ]

    return styles.container(
        rx.link(
        rx.grid(
            
            *cards,
            min_child_width="260px",
            spacing="6",
            gap="36px",
            width="100%",
            padding_bottom="60px",
            padding_y=["36px", "56px"],
            padding_top="20px",
            border_color= "#D9B775", 
            border="#D9B775",
           
            
        ),
         href="/recomendaciones",
        style={"text_decoration": "none"}, 
      
    )
    )
    

def footer() -> rx.Component:
    return rx.vstack(
        rx.text("© 2026 MARAK AJ. Todos los derechos reservados.", color="#759eef"),
        rx.hstack(
            rx.link("Instagram", href="https://instagram.com", underline="always"),
            rx.link("Términos", href="/terms", underline="always"),
            rx.link("Privacidad", href="/privacy", underline="always"),
            spacing="4",
            justify="center",
        ),
        padding_y="24px",
        bg="white",
        border_top="1px solid #eee",
        width="100%",
    )


def whatsapp_sticker() -> rx.Component:
    """Sticker flotante de WhatsApp para la página index."""
    return rx.link(
        rx.center(
            # Imagen del logo de WhatsApp
            rx.image(
                src="/whatsapp.png", # logo de WhatsApp
                width="60px", 
                height="60px",
                border_radius="full",
                box_shadow="lg",
                
            ),
            width="60px",
            height="60px",
            border_radius="30px",
            border_style="bold",
            bg="#C8C8C8", # Color de fondo de WhatsApp
            box_shadow="0px 4px 8px rgba(0, 0, 0, 0.4)",
            cursor="pointer",
            
            _hover={"box_shadow": "0px 6px 12px rgba(0, 0, 0, 0.6)"}
        ),
       href="https://wa.me/573215978263?text=Hola%2C%20estoy%20interesado%20en%20una%20pieza%20de%20MARAK%20AJ",
       is_external=True, # Abre el enlace en una nueva pestaña (o en la aplicación)
        
        # Estilos clave para hacerlo flotante
        position="sticky", 
        bottom="20px",    # 20px desde la parte inferior
        right="20px",     # 20px desde la parte derecha
        z_index="1000",   # Asegura que esté por encima de otros elementos
        
    )
