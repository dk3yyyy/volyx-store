"""Starts the Volyx PyWebIO store server."""
import os

from pywebio import config, start_server
from pywebio.session import hold, set_env

from app import StoreApp
from data import load_catalogue, load_users
from styles import CSS, FONT_URL

CATALOGUE = load_catalogue()
USERS = load_users()

STATIC_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")


@config(title="Volyx Gadget Store", description="A gadget store built with PyWebIO",
        css_file=[FONT_URL], css_style=CSS)
def main():
    set_env(output_animation=False)
    StoreApp(CATALOGUE, USERS).start()
    hold()


if __name__ == "__main__":
    start_server(main, port=8080, static_dir=STATIC_FOLDER)
