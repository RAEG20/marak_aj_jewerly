import reflex as rx
from .cart import CartState
from .utils import img_src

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
            border_radius="full",
            bg="#25D366", # Color de fondo de WhatsApp
            box_shadow="0px 4px 8px rgba(0, 0, 0, 0.4)",
            cursor="pointer",
            _hover={"box_shadow": "0px 6px 12px rgba(0, 0, 0, 0.6)"}
        ),
        href="https://wa.me/573002345678?text=Hola%20Marak%20AJ,%20quiero%20más%20información%20sobre%20sus%20productos.",
        is_external=True, # Abre el enlace en una nueva pestaña (o en la aplicación)
        
        # Estilos clave para hacerlo flotante
        position="sticky", 
        bottom="20px",    # 20px desde la parte inferior
        right="20px",     # 20px desde la parte derecha
        z_index="1000",   # Asegura que esté por encima de otros elementos
    )




