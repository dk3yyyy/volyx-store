"""Basket, checkout and order screens."""
from pywebio.output import put_button, put_scope, put_widget, use_scope
from pywebio.pin import pin, pin_on_change, put_input, put_select

import components as ui
import templates as tpl
from models import DELIVERY_OPTIONS, checkout_error, digits_only, find_delivery, money, nice_date
from screens.base import Screen


class BasketScreen(Screen):
    name = "basket"
    nav_tab = "basket"

    def render(self):
        app = self.app
        basket = app.basket
        standard = DELIVERY_OPTIONS[0]

        rows = []
        for product, quantity, line_total in basket.lines():
            rows.append(ui.basket_row(product, quantity, line_total, on_change=self.change_quantity))

        delivery_cost = standard.cost(basket.subtotal())
        nudge = ""
        if delivery_cost and standard.free_over:
            nudge = f"Add {money(standard.free_over - basket.subtotal())} more for free standard delivery."

        if basket.is_empty():
            actions = [put_button("Start shopping", onclick=lambda: app.go("home"), color="dark")]
        else:
            actions = [put_button("Keep shopping", onclick=lambda: app.go("home"), color="light"),
                       put_button("Checkout", onclick=self.checkout, color="primary")]

        put_widget(tpl.BASKET, {
            "has_items": not basket.is_empty(), "rows": rows,
            "total": [ui.page_total(basket.total(standard))],
            "subtotal": money(basket.subtotal()), "delivery": "Free" if delivery_cost == 0 else money(delivery_cost),
            "total_text": money(basket.total(standard)), "nudge": nudge,
            "error": [put_scope("form_error")], "actions": actions,
        })

    def change_quantity(self, product_id, amount):
        self.app.basket.change(product_id, amount)
        self.app.redraw()

    def checkout(self):
        problem = self.app.basket.stock_problem()
        if problem:
            self.show_error(problem)
            return
        self.app.go("checkout")


class CheckoutScreen(Screen):
    name = "checkout"
    nav_tab = "basket"

    def render(self):
        app = self.app
        if app.basket.is_empty():
            app.go("basket")
            return
        user = app.user
        self.delivery = DELIVERY_OPTIONS[0]

        options = []
        for option in DELIVERY_OPTIONS:
            cost = option.cost(app.basket.subtotal())
            options.append({"label": f"{option.label} ({'Free' if cost == 0 else money(cost)})", "value": option.code})

        put_widget(tpl.CHECKOUT, {
            "total": [put_scope("checkout_total")],
            "fields": [put_input("address", label="Delivery address", value=user.address,
                                 placeholder="12 Grey Street, Newcastle, NE1 6AE"),
                       put_select("delivery", label="Delivery options", options=options, value=self.delivery.code),
                       put_input("account_number", label="Account number", value=user.account_number,
                                 placeholder="8 digits, e.g. 12345678"),
                       put_input("sort_code", label="Sort code", value=user.sort_code, placeholder="e.g. 12-34-56")],
            "error": [put_scope("form_error")],
            "actions": [put_button("Back to basket", onclick=app.back, color="light"),
                        put_button("Place order", onclick=self.place_order, color="primary")],
            "summary": [put_scope("checkout_summary")],
        })
        self.refresh_totals()
        pin_on_change("delivery", onchange=self.change_delivery, clear=True)

    def refresh_totals(self):
        with use_scope("checkout_total", clear=True):
            ui.page_total(self.app.basket.total(self.delivery))
        with use_scope("checkout_summary", clear=True):
            ui.checkout_summary(self.app.basket, self.delivery)

    def change_delivery(self, code):
        self.delivery = find_delivery(code)
        self.refresh_totals()

    def place_order(self):
        app = self.app
        address = (pin.address or "").strip()
        account_number = pin.account_number or ""
        sort_code = pin.sort_code or ""

        problem = checkout_error(address, account_number, sort_code) or app.basket.stock_problem()
        if problem:
            self.show_error(problem)
            return

        digits = digits_only(sort_code)
        tidy_sort_code = f"{digits[0:2]}-{digits[2:4]}-{digits[4:6]}"
        order = app.basket.checkout(self.delivery, address, account_number)
        app.user.save_payment_details(address, digits_only(account_number), tidy_sort_code)
        app.user.orders.append(order)
        app.last_order = order
        app.go("order_placed")


class OrderPlacedScreen(Screen):
    name = "order_placed"
    nav_tab = "basket"

    def render(self):
        app = self.app
        order = app.last_order
        if order is None:
            app.go("home")
            return
        cost = "Free" if order.delivery_cost == 0 else money(order.delivery_cost)
        put_widget(tpl.ORDER_PLACED, {
            "total": money(order.total), "first_name": app.user.first_name(), "number": order.number,
            "items": ui.plural(order.item_count, "item"), "delivery": f"{order.delivery.label} ({cost})",
            "arrives": nice_date(order.arrives), "address": order.address, "paid_from": order.paid_from,
            "actions": [put_button("Back to home", onclick=lambda: app.go("home"), color="primary")],
        })


class OrderDetailsScreen(Screen):
    name = "order_details"
    nav_tab = "profile"

    def render(self, order_number):
        order = next((item for item in self.app.user.orders if item.number == order_number), None)
        if order is None:
            self.app.go("profile")
            return

        items = []
        for item in order.items:
            product = self.app.catalogue.find(item["product_id"])
            items.append({
                "name": item["name"],
                "image_url": product.image_url,
                "quantity": item["quantity"],
                "unit_price": money(item["unit_price"]),
                "line_total": money(item["line_total"]),
            })
        put_widget(tpl.ORDER_DETAILS, {
            "back": [put_button("Back to profile", onclick=self.app.back, color="light", small=True)],
            "number": order.number,
            "placed": nice_date(order.placed, with_year=True),
            "items": items,
            "subtotal": money(order.subtotal),
            "delivery_cost": "Free" if order.delivery_cost == 0 else money(order.delivery_cost),
            "total": money(order.total),
            "delivery": order.delivery.label,
            "arrives": nice_date(order.arrives, with_year=True),
            "address": order.address,
            "paid_from": order.paid_from,
        })
