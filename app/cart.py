import reflex as rx
from typing import Dict
from . import styles
from .models import Product, SEED
from urllib.parse import quote
from .utils import money_cop, img_src







def navbar() -> rx.Component:
    """Barra superior con branding, navegación y acceso al carrito."""
    
    count_var = CartState.total_count
    # Mostrar badge reactivamente usando rx.cond para una condición Var.
    cart_badge = rx.cond(
        count_var > 0, # Usa la variable de estado aquí
    rx.badge(count_var, color_scheme="red", border_radius="full", font_size="10px", padding_x="6px"), # Y aquí
    rx.fragment(),
    )

    return rx.hstack(
        rx.image(src=img_src("logo"), width="70px", height="60px", position="centered",padding_top="10px"),
        rx.text("MARAK AJ", weight="bold", size="6", letter_spacing="0.08em", padding_button="2px"),
        rx.spacer(),
         rx.text("🛒CARRITO", weight="bold", size="6", letter_spacing="0.08em", padding_right="10px", paddding_button="2px"),
       
        rx.spacer(),
       
        rx.link(rx.button("Colección"), href="/products"),
       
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



@rx.page(route="/cart", title="Carrito de Compras")
def cart()-> rx.Component:
 return rx.box(
     navbar(),
     hero(),
       
        bg="#094065",
        min_height="100vh",
    )



class CartState(rx.State):
    # product_id -> cantidad
    items: Dict[str, int] = {}
    total_count: int = 0

    def add(self, product_id: str) -> None:
        # valor actual o 0 (si es None, también lo trata como 0)
        current = self.items.get(product_id) or 0
        self.items[product_id] = current + 1
        self.total_count += 1

    def remove(self, product_id: str) -> None:
        current = self.items.get(product_id) or 0
        if current > 0:
            new_qty = current - 1
            if new_qty <= 0:
                # quitar del dict
                if product_id in self.items:
                    del self.items[product_id]
            else:
                self.items[product_id] = new_qty

            # nunca dejar total_count negativo
            self.total_count = max(0, self.total_count - 1)

    def clear(self) -> None:
        self.items = {}
        self.total_count = 0

   
    
    @rx.var
    def items_list(self) -> list[dict]:
        """Devuelve una lista de dicts con los productos del carrito."""
        prod_map = {p.id: p for p in SEED}
        data: list[dict] = []
        for pid, qty in self.items.items():
            if qty > 0 and pid in prod_map:
                p = prod_map[pid]
                data.append(
                    {
                        "id": p.id,
                        "name": p.name,
                        "price_cents": p.price_cents,
                        "qty": qty,
                    }
                )
        return data

    @rx.var
    def items_text(self) -> list[str]:
        prod_map = {p.id: p for p in SEED}
        out = []

        for pid, qty in self.items.items():
            if qty > 0 and pid in prod_map:
                p = prod_map[pid]
                out.append(f"{p.name} x{qty}")

        return out

    @rx.var
    def whatsapp_message(self) -> str:
        header = "Hola, estoy interesado en estas piezas de MARAK AJ:"
        if self.total_count > 0:
            body = "\n".join(self.items_text)
        else:
            body = "(Carrito vacío)"
        footer = "\n\n¿Me confirmas si la pieza sigue disponible y el total?"
        return f"{header}\n\n{body}{footer}"

    @rx.var
    def whatsapp_url(self) -> str:
        phone = "573215978263"  # <-- tu número sin "+"
        return f"https://wa.me/{phone}?text={quote(self.whatsapp_message, safe='')}"
    
   
def hero() -> rx.Component:
    return styles.container(
        rx.vstack(
            rx.heading("💎Ya casi!", size="9",text_align="center", padding_right="150px",
                width="100%",),
            rx.grid(
                rx.box(rx.text("Items Seleccionados:", weight="bold",width="100%", font_size=["20px","24px","32px"], color="darkcyan", text_align="center",),
                rx.text(CartState.total_count, font_size=["28px","36px","44px"], color="white", weight="bold", text_align="center", width="100%",),
                
                rx.text("Piezas únicas.", font_size=["16px","18px","20px"], color="white"),
                rx.divider(border_color="white"),
                rx.cond(
    CartState.total_count > 0,
    rx.vstack(
        rx.foreach(
            CartState.items_list,
           
            lambda line: rx.text(line, color="white", size="3"),
        ),
        spacing="2",
        width="100%",
        padding_top="12px",
        align_items="start",
    ),
    rx.text(
        "Todavía no has agregado piezas al carrito.",
        color="white",
        text_align="center",
        padding_y="16px",
    ),
),
                 

                width="100%",
                max_width="800px",
                margin="0 auto",
                padding_x=["16px", "24px", "32px"],   # ✅ responsivo
                padding_y=["20px", "28px", "40px"],
                border_radius="12px",
                bg="black",
                border_color="#D9B775",
                border_width="6px",
                padding_left="230px",

                


               
            
                
                
                
                
            ),
             
            ),
            
            

rx.hstack(
                rx.link(rx.button("Pasar a Caja $", size="3",), href=CartState.whatsapp_url, is_external=True,),
                rx.button("Limpiar carrito", on_click=CartState.clear, color_scheme="gray", variant="soft", size="3"),),
                spacing="3",
                justify="center",
                wrap="wrap",
                margin="0 auto",
                justify_items="center",

                
            ),
            padding_bottom="60px",
            padding_y=["36px", "56px"],
            padding_top="80px",
            padding_left="230px",
            border_color= "#D9B775", 
            border="#D9B775",
            width="100%",
            
           
            
        ),
         
    
def hero_item_row(item: dict) -> rx.Component:
    return rx.hstack(
        rx.image(
            src=img_src(item["photo"]),
            width="56px",
            height="56px",
            border_radius="8px",
            object_fit="cover",
        ),
        rx.vstack(
            rx.text(item["name"], weight="bold", size="3"),
            rx.text(
                f'{money_cop(item["price_cents"])} × {item["qty"]}',
                size="2",
                color=styles.MUTED,
            ),
            align_items="start",
            spacing="0",
        ),
        justify="start",
        spacing="3",
        width="100%",
    )

def hero_items_list() -> rx.Component:
    return rx.cond(
        CartState.total_count > 0,
        rx.vstack(
            rx.foreach(
                CartState.items_list,
                hero_item_row,
            ),
            spacing="3",
            width="100%",
        ),
        rx.text(
            "Todavía no has agregado piezas al carrito.",
            color="white",
            size="3",
            text_align="center",
            padding_y="16px",
        ),
    )