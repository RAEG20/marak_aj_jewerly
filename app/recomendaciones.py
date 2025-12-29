import reflex as rx 
from . import styles
from .models import Product
from typing import List
from .index import navbar



def recomendaciones_cards() -> rx.Component:
    """Genera un grid con tarjetas de recomendaciones."""
    def card(title: str, desc: str, icon: str) -> rx.Component:
        return rx.box(
            # Icono grande arriba
            rx.text(icon, font_size="32px", text_align="center", padding_bottom="6px"),
            rx.heading(title, size="5", text_align="center"),
            rx.text(desc, color=styles.MUTED, text_align="center", font="bold"),
            padding="18px",
            border="1px solid #eee",
            border_radius="12px",
            bg="white",
            box_shadow="0 6px 18px rgba(2,6,23,0.06)",
            height="100%",
        )

    icons = {
        "Materiales certificados": "🔒",
        "Acabado artesanal": "✨",
        "Recomendaciones": "⭐",
    }

    cards = [
        card("Quienes somos?", "En Marak AJ somos una casa de joyería contemporánea dedicada a crear piezas que trascienden lo cotidiano.Nacimos con la convicción de que cada diseño debe hablar por sí mismo: limpio, auténtico y cuidadosamente elaborado.Nuestra esencia combina precisión artesanal con una visión moderna del lujo. Cada colección es el resultado de un proceso riguroso, donde la selección de materiales, los acabados y la estética convergen en piezas diseñadas para permanecer en el tiempo.Marak AJ no es solo joyería: es una experiencia de valor, detalle y distinción", icons["Recomendaciones"]),
        card("¿Por Que Marak?", "Elegir Marak AJ es elegir una joya que ha sido pensada, diseñada y creada con intención.Nos inspiran la elegancia natural, las líneas puras y la delicadeza de los materiales nobles, pero sobre todo, nos inspira la persona que lleva cada pieza.Cada diseño equilibra belleza, durabilidad y carácter. No buscamos llamar la atención… buscamos que cada pieza la merezca.Por eso Marak AJ se ha convertido en un símbolo de estilo sutil, confiable y profundamente personal..", icons["Acabado artesanal"]),
        card("Compra Protegida", "Tu experiencia es tan importante como la joya que eliges. Por ello, todas tus compras en Marak AJ cuentan con:Garantía de autenticidad y calidad. Acompañamiento personalizado durante todo el procesoEnvíos seguros y monitoreados. Atención inmediata ante cualquier inquietudCada pieza llega a tus manos con la seguridad, el respaldo y el cuidado que caracterizan a Marak AJ.Tu confianza es nuestro estándar.", icons["Materiales certificados"]),
    ]

    return rx.grid(
        *cards,
        min_child_width="260px",
        gap="36px",
        width="100%",
        align_items="stretch",
        font_weight="bold",
    )

@rx.page(route="/recomendaciones", title="Recomendaciones")
def recomendaciones_page() -> rx.Component:
    return rx.box(
        navbar(),

        rx.vstack(
            rx.button(color_scheme="blue", variant="soft", size="1"),
            rx.heading("💍 Recomendaciones Especiales.", size="8", text_align="center"),
            padding_top="30px",
            padding_bottom="20px",
            z_index="10",
        ),

        # Insertar las tarjetas de recomendaciones aquíi
        styles.container(
            recomendaciones_cards(),
        ), 
 
        styles.container(
            rx.text(
                "Todo lo que una pieza puede significar, diseño único y calidad excepcional.",
                size="4",
                color=styles.MUTED,
                wrap="wrap",
                text_align="center",
            ),
            bg="#094065",
            min_child_width="260px",
            spacing="60px",
            gap="36px",
            width="100%",
            padding_bottom="60px",
            padding_y=["36px", "56px"],
            padding_top="20px",
            href="/recomendaciones",
        ),

        style=styles.global_styles(),
        bg="#094065",
        min_height="100vh",
    )
    