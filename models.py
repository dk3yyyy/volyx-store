"""Product, basket, delivery and order data and behaviour."""
import random
from datetime import date, timedelta

LOW_STOCK = 5


# --------------------------------------------------------------------------
# Helper functions
# --------------------------------------------------------------------------
def money(amount, pence=True):
    """Format an amount for display."""
    if pence or amount != int(amount):
        return f"£{amount:,.2f}"
    return f"£{int(amount):,}"


def nice_date(day, with_year=False):
    """Format a date for display."""
    if with_year:
        return f"{day.day} {day:%b %Y}"
    return f"{day:%A} {day.day} {day:%B}"


def working_days_after(start, days):
    """Return a date after the given number of weekdays, excluding weekends."""
    current = start
    counted = 0
    while counted < days:
        current += timedelta(days=1)
        if current.weekday() < 5:
            counted += 1
    return current


def digits_only(text):
    """Remove non-digits from text."""
    result = ""
    for character in text:
        if character.isdigit():
            result += character
    return result


def numeric_field_format_ok(text):
    """Check whether text contains digits, spaces or hyphens."""
    return all((character.isascii() and character.isdigit()) or character in " -" for character in text)


def checkout_error(address, account_number, sort_code):
    """Return the first checkout problem, or None."""
    if not address.strip():
        return "Add the delivery address."
    if not numeric_field_format_ok(account_number) or len(digits_only(account_number)) != 8:
        return "Account numbers are 8 digits, e.g. 12345678."
    if not numeric_field_format_ok(sort_code) or len(digits_only(sort_code)) != 6:
        return "Sort codes are 6 digits, e.g. 12-34-56."
    return None


def review_error(rating, comment):
    """Return the first review problem, or None."""
    if rating not in (1, 2, 3, 4, 5):
        return "Choose a rating from 1 to 5 stars."
    if len(comment.strip()) < 10:
        return "Write at least 10 characters so others know what you think."
    return None


# --------------------------------------------------------------------------
# Products and reviews
# --------------------------------------------------------------------------
class Review:
    def __init__(self, author, rating, comment, posted=None):
        self.author = author.strip()
        self.rating = int(rating)               # 1 to 5               # 1 to 5
        self.comment = comment.strip()
        self.posted = posted or date.today()

    def stars(self):
        return "★" * self.rating + "☆" * (5 - self.rating)

    def __repr__(self):
        return f"Review({self.author!r}, {self.rating}/5)"


class Product:
    def __init__(self, product_id, name, description, price, stock, image_url,
                 *, category="Other", specs=None, tag="", variants=None, show_pence=False,
                 variant_palette="default", gallery_images=None):
        self.product_id = product_id
        self.name = name
        self.description = description
        self.price = price
        self.stock = stock
        self.image_url = image_url
        self.category = category
        self.specs = specs or {}
        self.tag = tag
        self.variants = variants or []
        self.variant_palette = variant_palette
        self.gallery_images = gallery_images or []
        self.show_pence = show_pence
        self.reviews = []

    # ---- describing the product ----
    def summary(self):
        return self.description.split(". ")[0].rstrip(".") + "."

    def badge(self):
        if self.tag:
            return self.tag, "new"
        return "", ""

    def old_price(self):
        return None

    def searchable_text(self):
        return f"{self.name} {self.description} {self.category}".lower()

    # ---- stock ----
    def in_stock(self):
        return self.stock > 0

    def stock_status(self):
        if self.stock == 0:
            return "Out of stock", "out"
        if self.stock <= LOW_STOCK:
            return f"Only {self.stock} left", "low"
        return "In stock", "ok"

    def remove_stock(self, quantity):
        if quantity > self.stock:
            raise ValueError(f"Only {self.stock} {self.name} left")
        self.stock -= quantity

    # ---- reviews ----
    def add_review(self, review):
        self.reviews.append(review)

    def average_rating(self):
        if not self.reviews:
            return None
        total = 0
        for review in self.reviews:
            total += review.rating
        return round(total / len(self.reviews), 1)

    def newest_reviews(self):
        return sorted(self.reviews, key=lambda review: review.posted, reverse=True)

    def __repr__(self):
        return f"{type(self).__name__}({self.product_id}, {self.name!r}, {money(self.price, pence=False)})"


class SaleProduct(Product):
    def __init__(self, product_id, name, description, price, stock, image_url, *, was_price, **extras):
        super().__init__(product_id, name, description, price, stock, image_url, **extras)
        self.was_price = was_price

    def saving(self):
        return round(self.was_price - self.price, 2)

    def badge(self):
        return f"Save {money(self.saving(), pence=False)}", "sale"

    def old_price(self):
        return self.was_price


# --------------------------------------------------------------------------
# Catalogue
# --------------------------------------------------------------------------
class Catalogue:
    def __init__(self, products):
        self.products = list(products)
        self._by_id = {}
        for product in self.products:
            self._by_id[product.product_id] = product

    def find(self, product_id):
        return self._by_id[product_id]

    def categories(self):
        names = ["All"]
        for product in self.products:
            if product.category not in names:
                names.append(product.category)
        return names

    def search(self, query="", category="All", sort="featured"):
        words = query.lower().split()
        results = []
        for product in self.products:
            if category != "All" and product.category != category:
                continue
            text = product.searchable_text()
            matches_every_word = True
            for word in words:
                if word not in text:
                    matches_every_word = False
                    break
            if matches_every_word:
                results.append(product)

        if sort == "price-asc":
            results.sort(key=lambda p: p.price)
        elif sort == "price-desc":
            results.sort(key=lambda p: p.price, reverse=True)
        elif sort == "rating":
            results.sort(key=lambda p: (p.average_rating() or 0, len(p.reviews)), reverse=True)
        return results


# --------------------------------------------------------------------------
# Delivery, basket and orders
# --------------------------------------------------------------------------
class DeliveryOption:
    def __init__(self, code, label, price, working_days, free_over=None):
        self.code = code
        self.label = label
        self.price = price
        self.working_days = working_days
        self.free_over = free_over

    def cost(self, subtotal):
        if self.free_over is not None and subtotal >= self.free_over:
            return 0
        return self.price

    def arrival_date(self):
        return working_days_after(date.today(), self.working_days)


DELIVERY_OPTIONS = [
    DeliveryOption("standard", "Standard, 3 to 5 working days", 4.99, 5, free_over=50),
    DeliveryOption("next-day", "Next working day", 7.99, 1),
]


def find_delivery(code):
    for option in DELIVERY_OPTIONS:
        if option.code == code:
            return option
    return DELIVERY_OPTIONS[0]


class Basket:
    def __init__(self, catalogue):
        self.catalogue = catalogue
        self.quantities = {}

    def add(self, product_id):
        return self.change(product_id, 1)

    def change(self, product_id, amount):
        """Change quantity, or return False if it exceeds available stock."""
        product = self.catalogue.find(product_id)
        new_quantity = self.quantities.get(product_id, 0) + amount
        if new_quantity > product.stock:
            return False
        if new_quantity > 0:
            self.quantities[product_id] = new_quantity
        else:
            self.quantities.pop(product_id, None)
        return True

    def lines(self):
        result = []
        for product_id, quantity in self.quantities.items():
            product = self.catalogue.find(product_id)
            result.append((product, quantity, product.price * quantity))
        return result

    def item_count(self):
        count = 0
        for quantity in self.quantities.values():
            count += quantity
        return count

    def subtotal(self):
        total = 0
        for _product, _quantity, line_total in self.lines():
            total += line_total
        return total

    def total(self, delivery):
        if self.is_empty():
            return 0
        subtotal = self.subtotal()
        return subtotal + delivery.cost(subtotal)

    def stock_problem(self):
        for product, quantity, _line_total in self.lines():
            if quantity > product.stock:
                return f"Only {product.stock} {product.name} left. Lower the quantity in your basket to continue."
        return None

    def is_empty(self):
        return len(self.quantities) == 0

    def clear(self):
        self.quantities.clear()

    def checkout(self, delivery, address, account_number):
        order = Order(self, delivery, address, account_number)
        for product, quantity, _line_total in self.lines():
            product.remove_stock(quantity)
        self.clear()
        return order


class Order:
    def __init__(self, basket, delivery, address, account_number):
        self.number = f"VOLYX-{random.randint(100000, 999999)}"
        self.placed = date.today()
        self.items = [
            {"product_id": product.product_id, "name": product.name, "quantity": quantity,
             "unit_price": product.price, "line_total": line_total}
            for product, quantity, line_total in basket.lines()
        ]
        self.item_count = basket.item_count()
        self.subtotal = basket.subtotal()
        self.delivery = delivery
        self.delivery_cost = delivery.cost(self.subtotal)
        self.total = self.subtotal + self.delivery_cost
        self.address = address
        self.paid_from = f"Account ending {digits_only(account_number)[-4:]}"
        self.arrives = delivery.arrival_date()
