from data import shop_info, user_info, products
from server import run_server

# --- Підготовка товарів ---
def render_products(items):
    return "".join(
        f"<div><h3>{p['name']}</h3><p>{p['desc']}</p><p><strong>{p['price']}</strong></p></div>"
        for p in items
    )


with open("index.html", encoding="utf-8") as f:
    index_html = f.read().format(
        new_arrivals=render_products(products["new_arrivals"]),
        best_sellers=render_products(products["best_sellers"])
    )

with open("about.html", encoding="utf-8") as f:
    about_html = f.read().format(
        shop_description=shop_info["description"],
        user_about=user_info["about"]
    )


routes = {
    "/": (index_html, "text/html; charset=utf-8"),
    "/about": (about_html, "text/html; charset=utf-8"),
}


if __name__ == "__main__":
    run_server("localhost", 8080, routes)
