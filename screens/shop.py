"""Home, search, product and review screens."""
from functools import partial

from pywebio.output import put_button, put_scope, put_widget, toast, use_scope
from pywebio.pin import pin, pin_on_change, put_input, put_textarea

import components as ui
import templates as tpl
from data import FEATURED
from models import Review, money, review_error
from screens.base import Screen
from styles import INK


class HomeScreen(Screen):
    name = "home"
    nav_tab = "home"

    def render(self):
        app = self.app
        featured = app.catalogue.find(FEATURED["product_id"])
        put_widget(tpl.HERO, {
            "name": featured.name, "lede": FEATURED["lede"], "price": money(featured.price, pence=False),
            "image_url": FEATURED["image_url"], "specs": ui.spec_rows(dict(FEATURED["specs"])),
            "actions": [put_button("View product", onclick=partial(app.go, "product", product_id=featured.product_id),
                                   color="secondary"),
                        put_button("Add to basket", onclick=partial(app.add_to_basket, featured.product_id),
                                   color="dark")],
        })
        categories = app.catalogue.categories()[1:]
        put_widget(tpl.SEARCH_PANEL, {
            "field": [put_input("home_query", placeholder="Search products")],
            "button": [put_button("Search", onclick=self.search, color="dark")],
            "chips": [ui.category_chips(categories, active=None, on_pick=self.browse)],
        })
        products = app.catalogue.search()
        ui.heading("Shop all products", ui.plural(len(products), "item"))
        ui.product_grid(products, on_view=self.view_product, on_add=app.add_to_basket)
        ui.perks()
        ui.footer()
        ui.submit_on_enter(".search-panel")

    def search(self):
        self.app.search_query = pin.home_query or ""
        self.app.category = "All"
        self.app.go("search")

    def browse(self, category):
        self.app.search_query = ""
        self.app.category = category
        self.app.go("search")

    def view_product(self, product_id):
        self.app.go("product", product_id=product_id)


class SearchResultsScreen(Screen):
    name = "search"
    nav_tab = "home"

    def render(self):
        app = self.app
        put_widget(tpl.RESULTS_HEAD, {
            "heading": [put_scope("results_heading")],
            "field": [put_input("query", value=app.search_query, placeholder="Search products")],
            "button": [put_button("Search", onclick=self.search, color="dark")],
            "chips": [put_scope("chips")],
            "sort": [ui.sort_select(app.sort)],
        })
        put_scope("results")
        self.refresh()
        pin_on_change("sort", onchange=self.change_sort, clear=True)
        ui.submit_on_enter(".results-head")

    def refresh(self):
        app = self.app
        products = app.catalogue.search(app.search_query, app.category, app.sort)
        detail = ui.plural(len(products), "item")
        if app.search_query.strip():
            detail = f"for “{app.search_query.strip()}”, {detail}"
        elif app.category != "All":
            detail = f"in {app.category}, {detail}"

        with use_scope("results_heading", clear=True):
            ui.heading("Search results", detail)
        with use_scope("chips", clear=True):
            ui.category_chips(app.catalogue.categories(), app.category, on_pick=self.pick_category)
        with use_scope("results", clear=True):
            if products:
                ui.product_grid(products, on_view=self.view_product, on_add=app.add_to_basket)
            else:
                put_widget(tpl.NO_RESULTS, {
                    "query": app.search_query.strip() or app.category,
                    "actions": [put_button("Clear search", onclick=self.clear_search, color="dark")]})

    def search(self):
        self.app.search_query = pin.query or ""
        self.refresh()

    def pick_category(self, category):
        self.app.category = category
        self.refresh()

    def change_sort(self, sort):
        self.app.sort = sort
        self.refresh()

    def clear_search(self):
        pin.query = ""
        self.app.search_query = ""
        self.app.category = "All"
        self.refresh()

    def view_product(self, product_id):
        self.app.go("product", product_id=product_id)


class ProductScreen(Screen):
    name = "product"
    nav_tab = "home"

    def render(self, product_id):
        app = self.app
        product = app.catalogue.find(product_id)
        if getattr(self, "product_id", None) != product_id:
            self.product_id = product_id
            self.selected_variant = next(
                (variant for variant in product.variants
                 if variant.get("image_url") == product.image_url),
                None,
            ) or next((variant for variant in product.variants if variant.get("image_url")), None)
            self.gallery_index = 0
        gallery_images = list(product.gallery_images)
        main_image = self.selected_variant["image_url"] if self.selected_variant else product.image_url
        if gallery_images and main_image and gallery_images[0] != main_image:
            gallery_images.insert(0, main_image)
        self.gallery_images = gallery_images
        self.gallery_index = min(self.gallery_index, max(0, len(gallery_images) - 1))
        badge_text, badge_style = product.badge()
        stock_label, stock_style = product.stock_status()
        variant_name = self.selected_variant["name"] if self.selected_variant else ""
        put_widget(tpl.PRODUCT, {
            "back": [put_button("Back", onclick=app.back, color="light", small=True)],
            "review": [put_button("Write a review", onclick=partial(app.go, "write_review", product_id=product_id),
                                  color="light")],
            "add": [ui.add_button(product, partial(app.add_to_basket), small=False, color="dark")],
            "image_url": gallery_images[self.gallery_index] if gallery_images else main_image,
            "gallery": [ui.product_gallery(gallery_images, self.gallery_index, self.select_gallery_image,
                                            self.previous_image, self.next_image)],
            "name": product.name, "description": product.description,
            "variant_name": variant_name,
            "variants": [ui.color_variant_buttons(product.variants, variant_name, self.select_variant)]
            if product.variants else [],
            "variant_palette": product.variant_palette,
            "variants_pending": any(not variant.get("image_url") for variant in product.variants),
            "badge": badge_text, "badge_style": badge_style,
            "stock_label": stock_label, "stock_style": stock_style,
            "specs": ui.spec_rows(product.specs), "reviews": ui.review_rows(product),
            **ui.rating_info(product), **ui.list_price(product),
        })

    def select_variant(self, variant_name):
        product = self.app.catalogue.find(self.product_id)
        variant = next((item for item in product.variants if item["name"] == variant_name), None)
        if variant is None:
            toast("That colour option could not be found.", color="error")
            return
        if not variant.get("image_url"):
            toast(f"Photos for {variant_name} are coming soon.", color="warning")
            return
        self.selected_variant = variant
        self.gallery_index = 0
        self.app.redraw()

    def select_gallery_image(self, index):
        if not self.gallery_images:
            return
        self.gallery_index = index % len(self.gallery_images)
        self.app.redraw()

    def previous_image(self):
        self.step_gallery(-1)

    def next_image(self):
        self.step_gallery(1)

    def step_gallery(self, step):
        if not self.gallery_images:
            return
        self.gallery_index = (self.gallery_index + step) % len(self.gallery_images)
        self.app.redraw()


class WriteReviewScreen(Screen):
    name = "write_review"
    nav_tab = "home"

    def render(self, product_id):
        self.product = self.app.catalogue.find(product_id)
        self.rating = 0
        put_widget(tpl.WRITE_REVIEW, {
            "back": [put_button("Back", onclick=self.app.back, color="light", small=True)],
            "image_url": self.product.image_url, "name": self.product.name, "author": self.app.user.short_name(),
            "comment": [put_textarea("comment", label="Review comments", rows=5,
                                     placeholder="What did you like? What could be better?")],
            "stars": [put_scope("stars")],
            "error": [put_scope("form_error")],
            "post": [put_button("Post review", onclick=self.post, color="primary")],
        })
        self.draw_stars()

    def draw_stars(self):
        with use_scope("stars", clear=True):
            ui.star_picker(self.rating, on_pick=self.pick_rating)

    def pick_rating(self, stars):
        self.rating = stars
        self.draw_stars()
        self.clear_error()

    def post(self):
        comment = pin.comment or ""
        problem = review_error(self.rating, comment)
        if problem:
            self.show_error(problem)
            return
        self.product.add_review(Review(self.app.user.short_name(), self.rating, comment))
        self.app.back()
        toast("Review posted. Thanks for sharing.", color=INK)
