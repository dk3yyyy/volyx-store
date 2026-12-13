"""Product, review and demo account data."""
from datetime import date

from accounts import User, UserStore
from models import Catalogue, Product, Review, SaleProduct

FEATURED = {
    "product_id": 17,
    "image_url": "/static/images/iphone-duo-star-white-cutout.png",
    "lede": "Apple’s foldable iPhone brings a spacious inner display to a pocketable design.",
    "specs": [("Inner display", "7.6-inch OLED"), ("Outer display", "5.4-inch OLED"), ("Chip", "A20 Pro")],
}

PRODUCT_DATA = [
    dict(product_id=1, name="iPhone 18 Pro", price=1199, stock=24,
         image_url="/static/images/iphone-18-pro-glacier.webp", category="Phones",
         variant_palette="iphone",
         variants=[
             {"name": "Black", "image_url": "/static/images/iphone-18-pro-black.webp"},
             {"name": "Glacier", "image_url": "/static/images/iphone-18-pro-glacier.webp"},
             {"name": "Silver", "image_url": "/static/images/iphone-18-pro-silver.webp"},
             {"name": "Burgundy", "image_url": "/static/images/iphone-18-pro-burgundy.webp"},
         ],
         description="Apple's 2026 Pro iPhone, with a 6.3-inch 120Hz display and the A20 Pro chip. The 48MP main "
                     "camera now has a variable aperture, and the 4x telephoto reaches 8x optical-quality zoom.",
         specs={"Display": "6.3-inch OLED, up to 120 Hz", "Chip": "A20 Pro",
                "Cameras": "48 MP main, ultra wide and 4x telephoto", "Battery": "Up to 34 hours video playback",
                "Storage": "256GB", "Weight": "211 g"}),
    dict(product_id=13, name="iPhone 18 Pro Max", price=1299, stock=14, tag="New",
         image_url="/static/images/iphone-18-pro-max-burgundy.webp", category="Phones",
         variant_palette="iphone",
         variants=[
             {"name": "Black", "image_url": "/static/images/iphone-18-pro-max-black.webp"},
             {"name": "Glacier", "image_url": "/static/images/iphone-18-pro-max-glacier.webp"},
             {"name": "Silver", "image_url": "/static/images/iphone-18-pro-max-silver.webp"},
             {"name": "Burgundy", "image_url": "/static/images/iphone-18-pro-max-burgundy.webp"},
         ],
         description="The iPhone 18 Pro Max combines a 6.9-inch Super Retina XDR OLED display with ProMotion up to 120 Hz and Apple's A20 Pro chip. Its 48 MP Pro Fusion camera system includes a variable-aperture main camera, an ultra wide camera and a 4x telephoto camera with up to 8x optical-quality zoom. The 256GB model offers up to 43 hours of video playback and weighs 249 g.",
         specs={"Display": "6.9-inch OLED, ProMotion up to 120 Hz", "Chip": "A20 Pro",
                "Cameras": "48 MP main, ultra wide and 4x telephoto; up to 8x optical-quality zoom",
                "Battery": "Up to 43 hours video playback", "Storage": "256GB", "Weight": "249 g"}),
    dict(product_id=15, name="iPhone Air", price=1099, stock=12,
         image_url="/static/images/iphone-air-light-gold.webp", category="Phones",
         variant_palette="iphone-air",
         variants=[
             {"name": "Space Black", "image_url": "/static/images/iphone-air-space-black.webp"},
             {"name": "Cloud White", "image_url": "/static/images/iphone-air-cloud-white.webp"},
             {"name": "Light Gold", "image_url": "/static/images/iphone-air-light-gold.webp"},
             {"name": "Sky Blue", "image_url": "/static/images/iphone-air-sky-blue.webp"},
         ],
         description="Apple's iPhone Air pairs an ultra-thin 5.64 mm titanium design with a 6.5-inch ProMotion display and A19 Pro chip. Its 48 MP Fusion camera, 18 MP Center Stage front camera and up to 27 hours of video playback make it ready for everyday photos, calls and streaming.",
         specs={"Display": "6.5-inch OLED, ProMotion up to 120 Hz", "Chip": "A19 Pro",
                "Camera": "48 MP Fusion Main, 2x optical-quality Telephoto",
                "Front camera": "18 MP Center Stage", "Battery": "Up to 27 hours video playback",
                "Storage": "256GB", "Weight": "165 g", "SIM": "eSIM only"}),
    dict(product_id=17, name="iPhone Duo", price=1999, stock=6, tag="New",
         image_url="/static/images/iphone-duo-night-sky.jpeg", category="Phones",
         variant_palette="iphone-duo",
         variants=[
             {"name": "Night Sky", "image_url": "/static/images/iphone-duo-night-sky.jpeg"},
             {"name": "Star White", "image_url": "/static/images/iphone-duo-star-white.jpeg"},
         ],
         description="It opens to a 7.6-inch inner display and has a 5.4-inch outer display when folded. The foldable "
                     "iPhone combines an A20 Pro chip, titanium design and a "
                     "48MP Dual Fusion camera system.",
         specs={"Displays": "7.6-inch folding OLED and 5.4-inch outer OLED",
                "Chip": "Apple A20 Pro", "Camera": "48 MP Dual Fusion system",
                "Storage": "256GB", "Design": "Titanium foldable design", "Water resistance": "IP68"}),
    dict(product_id=2, name="MacBook Pro 14-inch with PROLED XDR (M5 Pro)", price=2899, stock=8,
         image_url="/static/images/macbook-pro-proled-xdr-space-black.webp", category="Laptops",
         variant_palette="default",
         variants=[
             {"name": "Space Black", "image_url": "/static/images/macbook-pro-proled-xdr-space-black.webp"},
             {"name": "Silver", "image_url": "/static/images/macbook-pro-proled-xdr-silver.webp"},
         ],
         gallery_images=[
             "/static/images/macbook-pro-proled-xdr-space-black.webp",
             "/static/images/macbook-pro-proled-xdr-silver.webp",
             "/static/images/macbook-pro-proled-xdr-finish-comparison.webp",
             "/static/images/macbook-pro-proled-xdr-keyboard-detail.webp",
             "/static/images/macbook-pro-proled-xdr-ports-detail.webp",
             "/static/images/macbook-pro-proled-xdr-display-detail.jpg",
         ],
         description="MacBook Pro pairs Apple's M5 Pro chip with a 14.2-inch PROLED XDR tandem OLED touchscreen. "
                     "The 14-inch M5 Pro model starts with 24GB of unified memory and 1TB of storage, and delivers "
                     "up to 24 hours of battery life in a slim 1.38 kg design.",
         specs={"Display": "14.2-inch PROLED XDR tandem OLED touchscreen, 3024 × 1986",
                "Chip": "Apple M5 Pro, 15-core CPU and 16-core GPU", "Memory": "24GB unified memory",
                "Storage": "1TB SSD", "Battery": "Up to 24 hours", "Weight": "1.38 kg",
                "Finishes": "Space Black or Silver"}),
    dict(product_id=3, name="Sony WH-1000XM6", price=298.00, stock=3, show_pence=True,
         image_url="/static/images/sony-wh-1000xm6-black.webp", category="Audio",
         variant_palette="sony",
         variants=[
             {"name": "Sand Pink", "image_url": "/static/images/sony-wh-1000xm6-sand-pink.webp"},
             {"name": "Olive Gray", "image_url": "/static/images/sony-wh-1000xm6-olive-gray.webp"},
             {"name": "Midnight Blue", "image_url": "/static/images/sony-wh-1000xm6-midnight-blue.webp"},
             {"name": "Sandstone", "image_url": "/static/images/sony-wh-1000xm6-sandstone.webp"},
             {"name": "Black", "image_url": "/static/images/sony-wh-1000xm6-black.webp"},
             {"name": "Platinum Silver", "image_url": "/static/images/sony-wh-1000xm6-platinum-silver.webp"},
         ],
         description="Foldable noise-cancelling headphones with up to 30 hours of playback with noise cancelling on. "
                     "A 3-minute charge gives about 3 hours of listening.",
         specs={"Noise cancelling": "HD Noise Cancelling Processor QN3", "Battery": "30 hours (40 with ANC off)",
                "Connection": "Bluetooth 5.3, LDAC, multipoint", "Weight": "254 g"}),
    dict(product_id=4, name="AirPods Pro 3", price=219, stock=40,
         image_url="/static/images/airpods-pro-3.jpeg", category="Audio",
         description="Apple's noise-cancelling earbuds, now with a heart rate sensor for workouts. They last up to "
                     "8 hours with noise cancelling on and are rated IP57 against sweat and water.",
         specs={"Battery": "Up to 8 hours (24 with the case)", "Health": "Heart rate sensing in workouts",
                "Water resistance": "IP57", "Ear tips": "Five sizes, XXS to L"}),
    dict(product_id=5, name="JBL Flip 7", price=99.99, was_price=129.99, stock=15,
         image_url="/static/images/jbl-flip-7-black.png", category="Audio",
         variant_palette="jbl-flip7",
         variants=[
             {"name": "Black", "image_url": "/static/images/jbl-flip-7-black.png"},
             {"name": "Blue", "image_url": "/static/images/jbl-flip-7-blue.png"},
             {"name": "Funky Black", "image_url": "/static/images/jbl-flip-7-funky-black.webp"},
             {"name": "Pink", "image_url": "/static/images/jbl-flip-7-pink.png"},
             {"name": "Purple", "image_url": "/static/images/jbl-flip-7-purple.png"},
             {"name": "Red", "image_url": "/static/images/jbl-flip-7-red.png"},
             {"name": "Sand", "image_url": "/static/images/jbl-flip-7-sand.png"},
             {"name": "Squad", "image_url": "/static/images/jbl-flip-7-squad.png"},
             {"name": "Turquoise", "image_url": "/static/images/jbl-flip-7-turquoise.webp"},
             {"name": "White", "image_url": "/static/images/jbl-flip-7-white.png"},
         ],
         description="A rugged Bluetooth speaker that's waterproof, dustproof, and has drop protection for falls of up "
                     "to 1 metre. It "
                     "plays for 14 hours, plus 2 more with Playtime Boost, and can play lossless audio over USB-C.",
         specs={"Output": "35 W", "Battery": "14 hours (+2 with Playtime Boost)",
                "Water resistance": "IP68", "Connection": "Bluetooth 5.4, Auracast, USB-C audio",
                "Weight": "560 g"}),
    dict(product_id=6, name="Apple Watch Series 12", price=369, stock=12,
         image_url="/static/images/apple-watch-series-12-natural-titanium-red-band.jpeg", category="Wearables",
         variant_palette="watch12",
         variants=[
             {"name": "Dark Bronze Aluminium", "image_url": "/static/images/apple-watch-series-12-dark-bronze.jpeg"},
             {"name": "Light Gold Aluminium", "image_url": "/static/images/apple-watch-series-12-light-gold.jpeg"},
             {"name": "Black Aluminium", "image_url": "/static/images/apple-watch-series-12-black.jpeg"},
             {"name": "Space Grey Aluminium", "image_url": "/static/images/apple-watch-series-12-space-grey.jpeg"},
             {"name": "Natural Titanium", "image_url": "/static/images/apple-watch-series-12-natural-titanium.jpeg"},
             {"name": "Radiant Gold Titanium", "image_url": "/static/images/apple-watch-series-12-radiant-gold-titanium.jpeg"},
             {"name": "Night Blue Ceramic", "image_url": "/static/images/apple-watch-series-12-night-blue-ceramic.jpeg"},
             {"name": "Pearl White Ceramic", "image_url": "/static/images/apple-watch-series-12-pearl-white-ceramic.jpeg"},
             {"name": "Natural Titanium with (PRODUCT)RED Sport Band", "image_url": "/static/images/apple-watch-series-12-natural-titanium-red-band.jpeg"},
         ],
         description="Apple's 2026 smartwatch, with an always-on display that reaches 2,000 nits. It tracks sleep, "
                     "workouts and heart health, adds a Readiness app and offers Hypertension notifications.",
         specs={"Display": "Always-On Retina, up to 2,000 nits", "Sizes": "42mm or 46mm",
                "Battery": "Up to 24 hours (38 in Low Power Mode)", "Charging": "0 to 80% in about 30 minutes",
                "Chip": "S11"}),
    dict(product_id=16, name="iPad Air 13-inch (M5)", price=949, stock=8,
         image_url="/static/images/ipad-air-13-m5-blue.webp", category="Tablets",
         variant_palette="ipad-air-m5",
         variants=[
             {"name": "Blue", "image_url": "/static/images/ipad-air-13-m5-blue.webp"},
             {"name": "Purple", "image_url": "/static/images/ipad-air-13-m5-purple.webp"},
             {"name": "Space Grey", "image_url": "/static/images/ipad-air-13-m5-space-grey.webp"},
             {"name": "Starlight", "image_url": "/static/images/ipad-air-13-m5-starlight.webp"},
         ],
         description="The 13-inch iPad Air combines Apple's M5 chip with a roomy Liquid Retina display. This Wi-Fi "
                     "model includes 128GB of storage and works with Apple Pencil Pro and Magic Keyboard for iPad Air.",
         specs={"Display": "13-inch Liquid Retina, 2732 × 2048, 600 nits",
                "Chip": "Apple M5", "Storage": "128GB", "Connectivity": "Wi-Fi",
                "Pencil": "Apple Pencil Pro and Apple Pencil (USB-C)", "Battery": "Up to 10 hours on Wi-Fi",
                "Weight": "616 g"}),
    dict(product_id=9, name="Fujifilm X100VI", price=1599, stock=2,
         image_url="/static/images/fujifilm-x100vi-silver.jpg", category="Cameras",
         variant_palette="fujifilm-x100vi",
         variants=[
             {"name": "Black", "image_url": "/static/images/fujifilm-x100vi-black.jpg"},
             {"name": "Silver", "image_url": "/static/images/fujifilm-x100vi-silver.jpg"},
         ],
         description="A compact camera with a 40MP sensor and a fixed 23mm f/2 lens with a 35mm-equivalent field of "
                     "view. In-body stabilisation gives up to 6 stops, and it records 6.2K video.",
         specs={"Sensor": "40.2MP X-Trans CMOS 5 HR (APS-C)", "Lens": "23mm f/2 (35mm equivalent)",
                "Stabilisation": "In-body, up to 6 stops", "Video": "6.2K at 30p, 4K at 60p",
                "Film simulations": "20"}),
    dict(product_id=10, name="Nintendo Switch 2", price=395.99, stock=30,
         image_url="/static/images/nintendo-switch-2.jpg", category="Gaming",
         description="Nintendo's handheld and TV console with a 7.9-inch 1080p screen and 256GB of storage. Dock it "
                     "to play on your TV in up to 4K, and snap the magnetic Joy-Con 2 controllers on and off.",
         specs={"Screen": "7.9-inch 1080p LCD, HDR10, up to 120 Hz", "Storage": "256GB (microSD Express up to 2TB)",
                "TV mode": "Up to 4K", "Battery": "About 2 to 6.5 hours", "Weight": "534 g with Joy-Con 2"}),
    dict(product_id=14, name="PS5 Ghost of Yōtei Limited Edition Bundle", price=519.99, stock=0,
         image_url="/static/images/ps5-ghost-of-yotei-gold-limited-edition.webp", category="Gaming",
         variant_palette="ps5-yotei",
         variants=[
             {"name": "Gold", "image_url": "/static/images/ps5-ghost-of-yotei-gold-limited-edition.webp"},
             {"name": "Black", "image_url": "/static/images/ps5-ghost-of-yotei-black-limited-edition.webp"},
         ],
         description="A 1TB PS5 console with a disc drive and Ghost of Yōtei Limited Edition artwork. The Gold edition is inspired by Atsu's iconic mask, while the Black edition draws on her expressive brushstroke paintings. Each bundle includes a matching DualSense controller and a full-game voucher that requires an internet connection and PlayStation Network account to redeem.",
         specs={"Storage": "1TB SSD", "Disc drive": "Included", "Controller": "Limited Edition DualSense", "Game": "Ghost of Yōtei full-game voucher", "Weight": "Approx. 3.2 kg"}),
    dict(product_id=11, name="Logitech MX Keys S", price=84.99, was_price=109.99, stock=18,
         image_url="/static/images/logitech-mx-keys-s.webp", category="Accessories",
         variant_palette="mx-keys",
         variants=[
             {"name": "Graphite", "image_url": "/static/images/logitech-mx-keys-s.webp"},
             {"name": "Pale Grey", "image_url": "/static/images/logitech-mx-keys-s-pale-grey.webp"},
         ],
         description="A full-size wireless keyboard with proximity-activated backlighting. It pairs with "
                     "up to three devices and lasts 10 days with the backlight on, or 5 months with it off.",
         specs={"Layout": "Full size with number pad", "Connection": "Bluetooth and Logi Bolt receiver",
                "Devices": "Up to 3, switch with one key", "Battery": "Up to 10 days (5 months, backlight off)",
                "Charging": "USB-C"}),
    dict(product_id=12, name="Anker 737 Power Bank", price=139.99, stock=55,
         image_url="/static/images/anker-737-power-bank.png", category="Accessories",
         description="A 24,000mAh power bank that can charge a laptop at up to 140W. Its screen shows the battery "
                     "level and charging speed, and it charges three devices at once.",
         specs={"Capacity": "24,000mAh (86.4Wh)", "Output": "Up to 140 W", "Ports": "2 USB-C, 1 USB-A",
                "Weight": "630 g"}),
]

REVIEW_DATA = [
    (1, "Priya S.", 5, "Battery easily lasts me a day and a half, and portraits look brilliant.", date(2026, 11, 28)),
    (1, "Tom W.", 4, "Fast, and the 8x zoom is great. It's a bit heavier than my old phone.", date(2026, 12, 3)),
    (1, "Chidi O.", 5, "Upgraded from an iPhone 14 Pro and the camera is a big step up.", date(2026, 12, 7)),
    (2, "Hannah L.", 5, "The bright PROLED display is lovely for design work, and M5 Pro stays fast under load.", date(2026, 11, 19)),
    (2, "Marcus B.", 4, "Plenty of power for coding and a great screen. I use a hub for my desk setup.", date(2026, 12, 1)),
    (3, "Aisha K.", 5, "The noise cancelling is excellent on the train, and they fold up now.", date(2026, 11, 30)),
    (3, "Liam P.", 4, "Comfortable for hours. The case is bigger than I expected.", date(2026, 12, 5)),
    (4, "Ben T.", 5, "They stay in on runs and the heart rate matches my watch.", date(2026, 11, 22)),
    (4, "Sofia R.", 4, "Great noise cancelling. I tried a few ear tip sizes to get the fit right.", date(2026, 12, 2)),
    (5, "Jade H.", 5, "Took it to the beach and it survived a dunk in the sea.", date(2026, 11, 15)),
    (5, "Owen D.", 4, "Loud for its size. The bass is good, not huge.", date(2026, 12, 4)),
    (6, "Fatima A.", 5, "The Readiness score is genuinely useful for planning workouts.", date(2026, 11, 26)),
    (6, "Ryan C.", 3, "Love the screen, but I still have to charge it every night.", date(2026, 12, 6)),
    (9, "Mei L.", 5, "The film simulations are so good I barely edit my photos.", date(2026, 11, 20)),
    (9, "Adam R.", 5, "Small enough to carry every day, and the stabilisation helps at night.", date(2026, 12, 3)),
    (10, "Kai M.", 5, "The bigger screen makes handheld play much nicer.", date(2026, 11, 18)),
    (10, "Leah S.", 4, "Great console, but the battery runs down fast in big games.", date(2026, 12, 1)),
    (11, "Noah E.", 5, "Quiet, comfortable keys, and switching between my laptop and PC is instant.", date(2026, 11, 27)),
    (11, "Isla B.", 4, "The backlight is clever, but it's a big keyboard for a small desk.", date(2026, 12, 9)),
    (12, "Sam J.", 5, "Charges my laptop and phone at the same time.", date(2026, 11, 21)),
    (12, "Ruby T.", 4, "Heavy, but it lasted a whole festival weekend.", date(2026, 12, 5)),
    (13, "Nina P.", 5, "The big display is bright and smooth, and the camera zoom is impressively clear.", date(2026, 12, 4)),
    (13, "Oliver M.", 4, "Battery comfortably lasts all day. It is a large phone, but the screen is great for video.", date(2026, 12, 9)),
    (14, "Maya T.", 5, "The Ghost of Yōtei artwork looks striking, and the matching controller feels great.", date(2026, 12, 2)),
    (14, "Ethan W.", 5, "A beautiful limited edition bundle. The game voucher was easy to redeem.", date(2026, 12, 8)),
    (15, "Amira K.", 5, "Surprisingly light and thin, with a lovely display and a camera that takes crisp photos.", date(2026, 12, 6)),
    (15, "Leo B.", 4, "Easy to carry all day and still feels fast. I wish it had a second rear camera.", date(2026, 12, 10)),
    (17, "Nina P.", 5, "The large inner screen is brilliant for reading and video, and it folds neatly into my pocket.", date(2026, 12, 8)),
    (17, "Oliver M.", 4, "A very capable foldable with a bright display. It takes a little time to get used to the hinge.", date(2026, 12, 10)),
    (16, "Zara Q.", 5, "The big screen is excellent for sketching, and the M5 keeps everything feeling smooth.", date(2026, 12, 7)),
    (16, "Dan F.", 4, "Great for reading and drawing. The 128GB fills quickly if you keep lots of video offline.", date(2026, 12, 10)),
]


def load_catalogue():
    products = []
    for details in PRODUCT_DATA:
        if "was_price" in details:
            products.append(SaleProduct(**details))
        else:
            products.append(Product(**details))
    catalogue = Catalogue(products)

    for product_id, author, rating, comment, posted in REVIEW_DATA:
        catalogue.find(product_id).add_review(Review(author, rating, comment, posted))
    return catalogue


DEMO_USERS = [
    dict(username="user", password="user1234", name="Josh Victor", email="josh@example.com",
         address="12 Grey Street, Newcastle upon Tyne, NE1 6AE",
         account_number="12345678", sort_code="12-34-56"),
]


def load_users():
    users = UserStore()
    for details in DEMO_USERS:
        user = User(details["username"], details["password"], details["name"], details["email"], details["address"])
        user.save_payment_details(details["address"], details["account_number"], details["sort_code"])
        users.add(user)
    return users
