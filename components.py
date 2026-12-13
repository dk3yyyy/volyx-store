"""Shared PyWebIO components used by the shop screens."""
from functools import partial

from pywebio.output import put_button, put_buttons, put_html, put_image, put_scope, put_widget
from pywebio.pin import put_select
from pywebio.session import run_js

import templates as tpl
from models import money, nice_date

SORT_OPTIONS = [("Featured", "featured"), ("Price, low to high", "price-asc"),
                ("Price, high to low", "price-desc"), ("Top rated", "rating")]

PERKS = [("truck", "Free delivery", "on orders over £50"),
         ("returns", "30-day returns", "if it's not right for you"),
         ("shield", "2-year warranty", "on every gadget")]

PERK_ICONS = {
    "truck": '<path d="M3 6h11v9H3zM14 9h4l3 3v3h-7z"/><circle cx="7" cy="17.5" r="2"/><circle cx="17" cy="17.5" r="2"/>',
    "returns": '<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5"/>',
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
}


# --------------------------------------------------------------------------
# Small helpers
# --------------------------------------------------------------------------
def plural(count, word):
    return f"{count} {word}" if count == 1 else f"{count} {word}s"


def list_price(product):
    """Build price values for the template."""
    old = product.old_price()
    return {
        "price": money(product.price, pence=product.show_pence),
        "was": money(old, pence=product.show_pence) if old else "",
    }


def rating_info(product):
    """Build rating values for the template."""
    average = product.average_rating()
    return {"rating": f"{average:.1f}" if average else "", "review_count": plural(len(product.reviews), "review")}


def spec_rows(specs):
    """Convert specifications to template rows."""
    rows = []
    for label, value in specs.items():
        rows.append({"label": label, "value": value})
    return rows


def submit_on_enter(container):
    """Submit a form when Enter is pressed."""
    run_js("""
        var root = document.querySelector(container);
        if (root) {
            root.querySelectorAll('input').forEach(function (box) {
                box.addEventListener('keydown', function (event) {
                    var button = root.querySelector('.submit button');
                    if (event.key === 'Enter' && button) { event.preventDefault(); button.click(); }
                });
            });
        }""", container=container)


# --------------------------------------------------------------------------
# Shared pieces
# --------------------------------------------------------------------------
def nav_bar(active_tab, basket_count, on_home, on_profile, on_basket):
    return put_widget(tpl.NAV, {
        "logo": [put_button("Volyx Store", onclick=on_home, link_style=True)],
        "home": [put_button("Home", onclick=on_home, color="light")],
        "profile": [put_button("Profile", onclick=on_profile, color="light")],
        "basket": [put_button("Basket", onclick=on_basket, color="light")],
        "count": str(basket_count) if basket_count else "",
        f"{active_tab}_active": True,
    })


def form_error(message):
    return put_widget(tpl.FORM_ERROR, {"message": message})


def form_notice(message):
    return put_widget(tpl.FORM_NOTICE, {"message": message})


def heading(title, detail=""):
    return put_widget(tpl.HEADING, {"title": title, "detail": detail})


def page_total(amount):
    return put_widget(tpl.PAGE_TOTAL, {"total": money(amount)})


def auth_page(title, intro, fields, submit, links, notice="", hint=""):
    """Render the shared authentication layout."""
    return put_widget(tpl.AUTH, {
        "art": "/static/images/volyx-product-range-hero.png",
        "title": title, "intro": intro, "hint": hint,
        "notice": [form_notice(notice)] if notice else [],
        "fields": fields, "error": [put_scope("form_error")],
        "submit": [submit], "links": links,
    })


def login_auth_page(title, intro, username, password, submit, links, notice="", hint=""):
    """Render the login layout."""
    return put_widget(tpl.LOGIN_AUTH, {
        "art": "/static/images/volyx-product-range-hero.png",
        "title": title, "intro": intro, "hint": hint,
        "notice": [form_notice(notice)] if notice else [],
        "username": [username], "password": [password],
        "error": [put_scope("form_error")], "submit": [submit], "links": links,
    })


def perks():
    items = ""
    for icon, title, detail in PERKS:
        items += (f'<li><svg viewBox="0 0 24 24" aria-hidden="true">{PERK_ICONS[icon]}</svg>'
                  f'<span><b>{title}</b> {detail}</span></li>')
    return put_html(f'<ul class="perks">{items}</ul>')


def footer():
    return put_html(tpl.FOOTER)


# --------------------------------------------------------------------------
# Products
# --------------------------------------------------------------------------
def category_chips(categories, active, on_pick):
    buttons = []
    for name in categories:
        buttons.append({"label": name, "value": name, "color": "dark" if name == active else "light"})
    return put_buttons(buttons, onclick=on_pick, small=True)


def sort_select(value):
    options = []
    for label, code in SORT_OPTIONS:
        options.append({"label": label, "value": code})
    return put_select("sort", options=options, value=value)


def add_button(product, on_add, small=True, color="dark"):
    """Render the add-to-basket or out-of-stock button."""
    if product.in_stock():
        return put_button("Add to basket", onclick=partial(on_add, product.product_id), color=color, small=small)
    return put_button("Out of stock", onclick=lambda: None, color="light", small=small, disabled=True)


def color_variant_buttons(variants, selected_name, on_select):
    buttons = [
        {
            "label": variant["name"],
            "value": variant["name"],
            "color": "primary" if variant["name"] == selected_name else "light",
            "disabled": not variant.get("image_url"),
        }
        for variant in variants
    ]
    return put_buttons(buttons, onclick=on_select, group=True)


def product_gallery(images, selected_index, on_select, on_previous, on_next):
    if not images:
        return put_html("")
    dots = [
        put_button("●", onclick=partial(on_select, index),
                   color="dark" if index == selected_index else "light", small=True)
        for index in range(len(images))
    ]
    return put_widget(tpl.PRODUCT_GALLERY, {
        "previous": [put_button("‹", onclick=on_previous, color="light")],
        "next": [put_button("›", onclick=on_next, color="light")],
        "dots": dots,
    })


def product_card(product, on_view, on_add):
    badge_text, badge_style = product.badge()
    stock_label, stock_style = product.stock_status()
    view = partial(on_view, product.product_id)
    return put_widget(tpl.CARD, {
        "summary": product.summary(), "badge": badge_text, "badge_style": badge_style,
        "stock_note": stock_label if stock_style != "ok" else "", "stock_style": stock_style,
        "sold_out": not product.in_stock(),
        "image": [put_image(product.image_url, title=product.name).onclick(view)],
        "name_btn": [put_button(product.name, onclick=view, link_style=True)],
        "add_btn": [add_button(product, on_add)],
        **rating_info(product), **list_price(product),
    })


def product_grid(products, on_view, on_add):
    cards = []
    for product in products:
        cards.append(product_card(product, on_view, on_add))
    return put_widget(tpl.GRID, {"cards": cards})


def review_rows(product):
    rows = []
    for review in product.newest_reviews():
        rows.append({"author": review.author, "rating": review.rating, "stars": review.stars(),
                     "comment": review.comment, "posted": nice_date(review.posted, with_year=True)})
    return rows


def star_picker(rating, on_pick):
    buttons = []
    for stars in range(1, 6):
        label = f"{stars} star" if stars == 1 else f"{stars} stars"
        buttons.append({"label": label, "value": stars, "color": "warning" if stars <= rating else "light"})
    text = f"{rating} out of 5" if rating else "Tap a star to rate it"
    output = put_widget(tpl.STARS, {"buttons": [put_buttons(buttons, onclick=on_pick)], "text": text})
    run_js("""
        document.querySelectorAll('.star-picker .btn').forEach(function(button, index) {
            var value = index + 1;
            button.setAttribute('aria-label', value + (value === 1 ? ' star' : ' stars'));
            button.setAttribute('aria-pressed', String(value === rating));
        });
    """, rating=rating)
    return output


# --------------------------------------------------------------------------
# Basket and checkout
# --------------------------------------------------------------------------
def basket_row(product, quantity, line_total, on_change):
    return put_widget(tpl.BASKET_ROW, {
        "image_url": product.image_url, "name": product.name,
        "qty": quantity, "unit": money(product.price), "line": money(line_total),
        "minus": [put_button("−", onclick=partial(on_change, product.product_id, -1), color="light", small=True)],
        "plus": [put_button("+", onclick=partial(on_change, product.product_id, 1), color="light", small=True,
                            disabled=quantity >= product.stock)],
        "remove": [put_button("Remove", onclick=partial(on_change, product.product_id, -quantity), link_style=True)],
    })


def checkout_summary(basket, delivery):
    items = []
    for product, quantity, line_total in basket.lines():
        items.append({"name": product.name, "qty": quantity, "line": money(line_total)})
    cost = delivery.cost(basket.subtotal())
    return put_widget(tpl.CHECKOUT_SUMMARY, {
        "items": items, "subtotal": money(basket.subtotal()),
        "delivery": "Free" if cost == 0 else money(cost), "total": money(basket.total(delivery)),
    })
