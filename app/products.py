# app/products.py
import reflex as rx
from typing import List
from .models import SEED, Product
from .utils import money_cop, img_src
from . import styles
from .cart import CartState
from .barra import navbar




def navbar() -> rx.Component:
    """Barra superior con branding, navegación y acceso al carrito."""
    # badge visible solo si hay items
 #   count = CartState.item_count()
    # Mostrar badge reactivamente usando rx.cond para una condición Var.
  #  cart_badge = rx.cond(
   #     count >= 0,
    #    rx.badge(count, color_scheme="red", border_radius="full", font_size="10px", padding_x="6px"),
     #   rx.fragment(),
    #)

    return rx.hstack(
        rx.image(src=img_src("logo"), width="70px", height="60px", position="centered",padding_top="10px"),
        rx.text("MARAK AJ", weight="bold", size="6", letter_spacing="0.08em", paddding_button="2px"),
        rx.spacer(),
        
         rx.link(
            rx.hstack(
                rx.text("🛒", size="7", padding_right="20px"),
                rx.badge(
              #      count,  
                    color_scheme="cyan",
                    border_radius="full",
                    font_size="12px",
                    padding_x="6px",
                    padding_right="40px",
                ),
                spacing="1",
            ),
            href="/cart"
        ),
        rx.link(rx.button("Contacto💬"), href="/contact"),
        padding_y="6px",
        padding_x=["16px", "24px", "32px"],
        position="sticky",
        top="0",
        z_index="10",
        bg="white",
        width="100%",
        border_bottom="6px solid #eee",
        border_top="5px solid #094065", 
        border_radius="12px",

        border_style="bold",
        align="center",
        
      
    )



def product_card(p: Product) -> rx.Component:
    # Obtener cantidad actual en carrito (0 si no existe)
    qty = CartState.items.get(p.id, 0)

    return rx.box( 
        # Envolver la imagen en un contenedor con relación de aspecto
        rx.box(
            rx.aspect_ratio(
                rx.box(
                   
                    
                    rx.image(
                        src=img_src(p.photo),
                        width="100%",
                        height="100%",
                        object_fit="cover",         # recorte uniforme
                        object_position="center",   # centrado del recorte
                        alt=p.name,
                        loading="lazy",
                        border_radius="12px",
                       
                    ),
                    position="relative",
                    width="100%",
                    height="100%",
                    padding_top="30px",
                ),
                ratio=1.5,   # 3:2 -> ajusta a 1.333 (4/3) o 1 (cuadrado) si prefieres
            ),
            position="relative",
        ),

        # Badge de precio flotante (único precio)
        rx.box(
         #precio no dfinido   money_cop(p.price_cents),  
            position="relative_centered",
            text_position="center",
            text_align="center",
            text_padding_right="80px",
            top="10px",
            right="10px",
            width="50%",
            bg="black",
            color="#D0D1D5",
            padding_x="10px",
            padding_y="6px",
            border_radius="12px",
            font_weight="semibold",
            box_shadow="0 6px 18px rgba(2,6,23,0.08)",
            z_index="2",
        ), 

         
        # Texto
        rx.vstack(
            rx.text(p.name, weight="bold", size="4"),
            # si mantienes el badge, evita repetir el precio abajo:
            # rx.text(money_cop(p.price_cents), color=styles.MUTED, weight="semibold"),
            spacing="2",
            padding_top="10px",
            color="white",

        ),
         
            rx.button(
            "Seleccionar producto",
            size="3",
            width="100%",
            color="#0A1955",
            bg_color="#FFFFFF",
            margin_top="8px",
            magin_side="200px",
             on_click=lambda: CartState.add(p.id),
            
        ),


        # Controles de interacción con el carrito: - qty +
        #rx.hstack( 
            # Mostrar el botón de quitar usando rx.cond para evaluar la Var reactiva
         #   rx.cond(
          #      qty > 0,
                # using size "2" (small) instead of unsupported "sm"
           #     rx.button("−", size="2", variant="outline", color_scheme="red", on_click=lambda pid=p.id:CartState.remove(p.id), aria_label=f"Quitar {p.name}"),
            #    rx.fragment(),
           # ),
            # Mostrar la cantidad usando la Var `qty` directamente
          #  rx.badge(qty, padding_x="8px", border_radius="8px"),
           # # use size "2" for compact button
            #rx.button("+", size="2", color_scheme="green", on_click=lambda pid=p.id:CartState.add(p.id), aria_label=f"Añadir {p.name}"),
            #spacing="3",
            #justify="center",
            #padding_top="10px",
       # ),

        # Estilo de la card
        padding="14px",
        border="1px solid #eee",
        border_radius="16px",
        bg="#094065",
        height="100%",
        overflow="hidden",   # <- evita desbordes de imagen
        box_shadow="0 8px 20px rgba(2,6,23,0.06)",
        transition="transform 180ms ease, box-shadow 180ms ease, border-color 120ms ease",
        _hover={
            "transform": "translateY(-6px)",
            "boxShadow": "0 24px 48px rgba(2,6,23,0.12)",
            "borderColor": "rgba(0,0,0,0.06)",
        },
    )


@rx.page(route="/products", title="Colección", )



def products() -> rx.Component:
    cards: List[rx.Component] = [product_card(p) for p in SEED]
   
    
    return styles.container(
        

        navbar(),
    
       
         
        rx.vstack(
            
            
            rx.heading("Colección", padding_left="5px",padding_right="5px",
            size="9",border_radius="10px",bg="#8AD2F1",box_shadow="0 8px 20px rgba(2,6,23,0.06)",height="100%", border="10px solid #eee", text_align="center"),
            rx.text(
                "Descubre nuestras prendas artisticas, destacadas por su diseño artesanal y materiales certificados : ",
                color="white",
                text_align="center",
                max_width="800px",
                font_weight="bold",
                box_shadow="0 8px 20px rgba(2,6,23,0.06)",
                border_radius="10px",
                Width="100%",
                bg_color="#000000",
                magin_Side="200px",
                margin_top="20px",
            ),
            rx.grid(
                *cards,
                min_child_width="260px",
                gap="20px",
                width="100%",
                align_items="stretch",   # todas las cards misma altura
            ),
            spacing="6",
            width="100%",
            padding_y="16px",
        ),
        bg="#094065",
    )

