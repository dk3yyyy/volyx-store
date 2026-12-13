# Volyx gadget store (PyWebIO)

A gadget shop built from the wireframe, written entirely in Python with PyWebIO.

## Run it

```
pip install -r requirements.txt
python main.py
```

Open http://localhost:8080 and log in with **username `user`, password `user1234`**, or register a new account. The login page has a Show/Hide password control and a button to fill in the demo credentials.

## Screens in the wireframe

| Wireframe screen | Class | File |
|---|---|---|
| Log in | `LoginScreen` | `screens/account.py` |
| Password Reset | `PasswordResetScreen` | `screens/account.py` |
| Register (linked from Log in) | `RegisterScreen` | `screens/account.py` |
| Home (logo, featured product, search) | `HomeScreen` | `screens/shop.py` |
| Search Results | `SearchResultsScreen` | `screens/shop.py` |
| Product (back, write a review, add to basket, reviews, colour options, image gallery) | `ProductScreen` | `screens/shop.py` |
| Write Review (comments, 5-star rating) | `WriteReviewScreen` | `screens/shop.py` |
| Basket | `BasketScreen` | `screens/checkout.py` |
| Checkout (address, delivery options, account number, sort code) | `CheckoutScreen` | `screens/checkout.py` |
| Order Placed | `OrderPlacedScreen` | `screens/checkout.py` |
| Profile (picture, name, address, email, bank details) | `ProfileScreen` | `screens/account.py` |
| Order Details (items with product images, totals, delivery and payment summary) | `OrderDetailsScreen` | `screens/checkout.py` |

## The arrows in the wireframe

| From | Action | Goes to |
|---|---|---|
| Log in | Log in button | Home |
| Log in | Forgot password? | Password Reset |
| Password Reset | Reset password | Log in |
| Home | Search button | Search Results |
| Search Results | Product image or name | Product |
| Product | Back | Search Results (with the same search) |
| Product | Write a review | Write Review |
| Product | Add to basket | Stay on Product; the basket count updates |
| Product or Search Results | Basket tab | Basket |
| Basket | Checkout | Checkout |
| Checkout | Place order | Order Placed |
| Order Placed | Back to home | Home |
| Home, Profile, Basket tabs | on every logged-in screen | that screen |
| Logo | on every logged-in screen | Home |

On a phone the Home / Profile / Basket tabs sit along the bottom, like the wireframe.

## How the files fit together

```
main.py ──► app.py (StoreApp: state, go(), back())
                 │
                 ▼
           screens/  one class per screen, all inheriting from Screen
                 │
                 ├──► components.py  (shared pieces: nav bar, product card...)
                 │         └──► templates.py (HTML)
                 ▼
     models.py (Product, Review, Basket...)   accounts.py (User, UserStore)
                 ▲                                  ▲
                 └────────────── data.py ───────────┘
                         (products, reviews, demo user)

styles.py ──► main.py   (CSS handed to PyWebIO)
static/images/          (product pictures)
```

All screens appear on one web page. `StoreApp.go("basket")` clears the main area and asks the
Basket screen to draw itself there. The visitor's app state, including their login and basket,
stays in the `StoreApp` while screens change.

Adding an item from a product page updates the basket count without navigating away. Use the
Basket tab when you want to review items or start checkout. Clicking an order number in Profile
opens its details, including a thumbnail for each product.

## Where to find classes, functions and loops

| Concept | Example | File |
|---|---|---|
| Classes | `Product`, `Review`, `Catalogue`, `Basket`, `DeliveryOption`, `Order` | `models.py` |
| | `User`, `UserStore` | `accounts.py` |
| | `StoreApp` | `app.py` |
| Inheritance | `SaleProduct(Product)` overrides `badge()` and `old_price()` | `models.py` |
| | Every screen inherits from `Screen` and writes its own `render()` | `screens/` |
| Objects inside objects | A `Product` keeps a list of `Review`s; a `User` keeps a list of `Order`s | `models.py`, `accounts.py` |
| Functions | `checkout_error()`, `review_error()`, `working_days_after()` | `models.py` |
| | `hash_password()`, `registration_error()` | `accounts.py` |
| | `product_card()`, `nav_bar()`, `star_picker()` | `components.py` |
| `for` loops | `Basket.subtotal()`, `Product.average_rating()`, `User.initials()` | `models.py`, `accounts.py` |
| | `StoreApp.__init__` makes one object per screen class | `app.py` |
| Nested loop | `Catalogue.search()` checks every word you type against every product | `models.py` |
| `while` loop | `working_days_after()` counts forward, skipping weekends | `models.py` |

## Products and images

Product names, prices, descriptions, colour variants and image paths are configured in `data.py`.
Product images are stored in `static/images/`; the paths below show each product's default image.
Colour options use the product's `variants` list, and the MacBook Pro also has a multi-image gallery.
The Home page features the iPhone Duo using `iphone-duo-star-white-cutout.png`. Order details use
each product's default image from the catalogue.

| Product | Image file |
|---|---|
| iPhone 18 Pro | `iphone-18-pro-glacier.webp` |
| iPhone 18 Pro Max | `iphone-18-pro-max-burgundy.webp` |
| iPhone Air | `iphone-air-light-gold.webp` |
| iPhone Duo | `iphone-duo-night-sky.jpeg` |
| MacBook Pro 14-inch with PROLED XDR (M5 Pro) | `macbook-pro-proled-xdr-space-black.webp` |
| Sony WH-1000XM6 | `sony-wh-1000xm6-black.webp` |
| AirPods Pro 3 | `airpods-pro-3.jpeg` |
| JBL Flip 7 | `jbl-flip-7-black.png` |
| Apple Watch Series 12 | `apple-watch-series-12-natural-titanium-red-band.jpeg` |
| iPad Air 13-inch (M5) | `ipad-air-13-m5-blue.webp` |
| Fujifilm X100VI | `fujifilm-x100vi-silver.jpg` |
| Nintendo Switch 2 | `nintendo-switch-2.jpg` |
| PS5 Ghost of Yōtei Limited Edition Bundle | `ps5-ghost-of-yotei-gold-limited-edition.webp` |
| Logitech MX Keys S | `logitech-mx-keys-s.webp` |
| Anker 737 Power Bank | `anker-737-power-bank.png` |

The reviews are made-up sample data.

## Notes

- Passwords are stored as salted hashes, never as typed.
- Bank details are shown with all but the last 4 digits hidden in the profile and order summaries.
- This is a demo: no money is taken, and everything (accounts, stock, reviews, orders) is kept in
  memory, so it resets when you restart the server.
