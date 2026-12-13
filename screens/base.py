"""Base class and shared helpers for shop screens."""
from pywebio.output import clear, use_scope

import components as ui


class Screen:
    name = ""
    needs_login = True
    show_nav = True
    nav_tab = None          # active navigation tab

    def __init__(self, app):
        self.app = app

    def render(self, **params):
        raise NotImplementedError(f"{type(self).__name__} needs a render() method")

    def show_error(self, message):
        with use_scope("form_error", clear=True):
            ui.form_error(message)

    def clear_error(self):
        clear("form_error")
