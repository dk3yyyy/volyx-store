"""Runs the shop for one visitor and handles screen navigation."""
from pywebio.output import put_scope, toast, use_scope
from pywebio.session import run_js

import components as ui
from models import Basket
from screens import ALL_SCREENS
from styles import INK


class StoreApp:
    def __init__(self, catalogue, users):
        self.catalogue = catalogue
        self.users = users
        self.user = None                # None until login succeeds
        self.basket = Basket(catalogue)
        self.search_query = ""
        self.category = "All"
        self.sort = "featured"
        self.last_username = ""
        self.last_order = None

        self.current = None             # (screen name, parameters)
        self.history = []               # previous screens for Back
        self.screens = {}
        for screen_class in ALL_SCREENS:
            self.screens[screen_class.name] = screen_class(self)

    def start(self):
        put_scope("nav")
        put_scope("main")
        self.go("login")

    # ---------- moving between screens ----------
    def go(self, name, remember=True, **params):
        """Show a screen, e.g. go("product", product_id=3)."""
        screen = self.screens[name]
        if screen.needs_login and self.user is None:
            screen, params = self.screens["login"], {}

        if screen.name in {"home", "profile", "basket"} or not screen.needs_login:
            self.history.clear()
        elif remember and self.current:
            self.history.append(self.current)

        self.current = (screen.name, params)
        self.draw()

    def back(self):
        """Return to the previous screen, or Home if there isn't one."""
        if self.history:
            self.current = self.history.pop()
            self.draw()
        else:
            self.go("home")

    def draw(self, scroll_to_top=True):
        assert self.current is not None, "No screen has been selected yet"
        name, params = self.current
        screen = self.screens[name]
        self.draw_nav()
        with use_scope("main", clear=True):
            screen.render(**params)
        if scroll_to_top:
            run_js("window.scrollTo(0, 0)")

    def redraw(self):
        """Draw the current screen again in place, e.g. after the basket changes."""
        self.draw(scroll_to_top=False)

    def draw_nav(self):
        assert self.current is not None, "No screen has been selected yet"
        screen = self.screens[self.current[0]]
        with use_scope("nav", clear=True):
            if screen.show_nav:
                ui.nav_bar(screen.nav_tab, self.basket.item_count(),
                           on_home=lambda: self.go("home"),
                           on_profile=lambda: self.go("profile"),
                           on_basket=lambda: self.go("basket"))

    # ---------- logging in and out ----------
    def log_in(self, user, welcome):
        self.user = user
        self.go("home")
        toast(welcome, color=INK)

    def log_out(self):
        self.user = None
        self.basket.clear()
        self.last_order = None
        self.go("login", notice="You're logged out. See you soon.")

    # ---------- basket ----------
    def add_to_basket(self, product_id, go_to_basket=False):
        product = self.catalogue.find(product_id)
        if not self.basket.add(product_id):
            if product.stock == 0:
                message = f"{product.name} is out of stock."
            else:
                message = f"There are only {product.stock} {product.name} in stock, and they're all in your basket."
            toast(message, color="error", duration=3.5)
            return

        if go_to_basket:
            self.go("basket")
            toast(f"Added {product.name} to your basket.", color=INK)
        else:
            self.draw_nav()
            toast(f"Added {product.name} to your basket. Tap to view it.", color=INK, duration=2.5,
                  onclick=lambda: self.go("basket"))
