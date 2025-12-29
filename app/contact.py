import reflex as rx
from typing import Dict
from . import styles
from .models import Product, SEED
from .utils import money_cop, img_src


def navbar() -> rx.Component:
    """Barra superior con branding, navegación y acceso al carrito."""
    # badge visible solo si hay items
    

    return rx.hstack(
        rx.image(src=img_src("logo"), width="70px", height="60px", position="centered",padding_top="10px"),
        rx.text("MARAK AJ", weight="bold", size="6", letter_spacing="0.08em", padding_button="2px"),
        rx.spacer(),
         rx.text("👤CONTACTO", weight="bold", size="6", letter_spacing="0.08em", padding_right="160px", paddding_button="2px"),
       
        rx.spacer(),
       
        rx.link(rx.button("Colección"), href="/products"),
       
        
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






@rx.page(route="/contact", title="Comunicate con un asesor")

def contact() -> rx.Component:
  return rx.box(
     navbar(),
     hero(),
       
        bg="#094065",
        min_height="100vh",
     
  )   

def hero() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.heading("Contacto", size="7", letter_spacing="0.08em"),
            rx.text(
                "En MARAK AJ creemos en las conversaciones claras y personales. "
                "Cada pieza comienza con una intención, y cada consulta merece atención directa.",
                color="white",
                max_width="600px",
                text_align="center",
                font_weight="bold",
            ),

            rx.divider(),

            rx.vstack(
                rx.text("📍 Santa Marta, Colombia"),
                rx.text("📞 WhatsApp: +57 3215978263"),
                rx.text("📧 Instagram: @_marak_aj"),
                rx.text("🕒 todos los dias · 9:00 a.m. – 7:00 p.m."),
                spacing="2",
                font_weight="bold",
            ),

            rx.text(
                "Si deseas información sobre una pieza, disponibilidad o personalización, "
                "escríbenos directamente. Nuestro equipo te acompañará de forma cercana y discreta.",
                color="white",
                max_width="600px",
                text_align="center",
                font_weight="bold",
            ),

            rx.link(
                rx.button("Hablar con un asesor", size="3"),
                href="https://wa.me/57XXXXXXXXX?text=Hola%2C%20estoy%20interesado%20en%20una%20pieza%20de%20MARAK%20AJ",
                is_external=True,
            ),

            spacing="5",
            align="center",
        ),
        padding_y="80px",
        min_height="100vh",
        style=styles.global_styles(),
    )      


   
