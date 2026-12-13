"""HTML templates for the shop screens and reusable widgets."""
import re


def with_slots(template):
    return re.sub(r"\[\[(\w+)\]\]",
                  lambda match: "{{#%s}}{{& pywebio_output_parse}}{{/%s}}" % (match[1], match[1]),
                  template)


# --------------------------------------------------------------------------
# Shared pieces
# --------------------------------------------------------------------------
NAV = with_slots("""
<nav class="topnav" aria-label="Main">
  <div class="logo-slot">[[logo]]</div>
  <div class="tabs">
    <div class="tab tab-home{{#home_active}} active{{/home_active}}">[[home]]</div>
    <div class="tab tab-basket{{#basket_active}} active{{/basket_active}}">[[basket]]{{#count}}<span class="tab-count" aria-hidden="true">{{count}}</span>{{/count}}</div>
    <div class="tab tab-profile{{#profile_active}} active{{/profile_active}}">[[profile]]</div>
  </div>
</nav>""")

FORM_ERROR = """<p class="form-error" role="alert">{{message}}</p>"""
FORM_NOTICE = """<p class="form-notice" role="status">{{message}}</p>"""

HEADING = """<div class="heading"><h1 class="page-title">{{title}}</h1><span>{{detail}}</span></div>"""

PAGE_TOTAL = """<p class="page-total">Total <b>{{total}}</b></p>"""

FOOTER = """
<footer class="site-foot">
  <div class="brand small"><span class="brand-mark">V</span>Volyx Store</div>
</footer>"""

# --------------------------------------------------------------------------
# Log in, register, password reset
# --------------------------------------------------------------------------
AUTH = with_slots("""
<section class="auth">
  <div class="auth-art" aria-hidden="true">
    <div class="hero-glow"></div><img src="{{art}}" alt=""><div class="hero-shadow"></div>
    <p class="auth-tagline">Phones, laptops, audio and more, with free delivery on orders over £50.</p>
  </div>
  <div class="auth-panel">
    <div class="brand"><span class="brand-mark">V</span>Volyx Store</div>
    <h1 class="auth-title">{{title}}</h1>
    {{#intro}}<p class="auth-intro">{{intro}}</p>{{/intro}}
    [[notice]]
    <div class="form">[[fields]]</div>
    [[error]]
    <div class="submit">[[submit]]</div>
    <div class="auth-links">[[links]]</div>
    {{#hint}}<p class="auth-hint">{{hint}}</p>{{/hint}}
  </div>
</section>""")

LOGIN_AUTH = with_slots("""
<section class="auth">
  <div class="auth-art" aria-hidden="true">
    <div class="hero-glow"></div><img src="{{art}}" alt=""><div class="hero-shadow"></div>
    <p class="auth-tagline">Phones, laptops, audio and more, with free delivery on orders over £50.</p>
  </div>
  <div class="auth-panel">
    <div class="brand"><span class="brand-mark">V</span>Volyx Store</div>
    <h1 class="auth-title">{{title}}</h1>
    <p class="auth-intro">{{intro}}</p>
    [[notice]]
    <div class="form">
      [[username]]
      <div class="login-password">[[password]]<button type="button" class="btn btn-link login-password-toggle" aria-label="Show password" onclick="window.volyxTogglePassword(this)">Show</button></div>
    </div>
    [[error]]
    <div class="submit">[[submit]]</div>
    <div class="auth-links">[[links]]</div>
    <p class="auth-hint">{{hint}}</p>
  </div>
</section>""")

# --------------------------------------------------------------------------
# Home and search results
# --------------------------------------------------------------------------
HERO = with_slots("""
<section class="hero">
  <div class="hero-copy">
    <h1 class="hero-title">{{name}}</h1>
    <p class="hero-lede">{{lede}}</p>
    <dl class="hero-specs">{{#specs}}<div><dt>{{label}}</dt><dd>{{value}}</dd></div>{{/specs}}</dl>
    <div class="hero-buy"><span class="hero-price">{{price}}</span><div class="hero-actions">[[actions]]</div></div>
  </div>
  <div class="hero-stage"><div class="hero-glow"></div><img src="{{image_url}}" alt="{{name}}, front and back"><div class="hero-shadow"></div></div>
</section>""")

SEARCH_PANEL = with_slots("""
<section class="search-panel">
  <h2 class="section-title">Search products</h2>
  <div class="search-row"><div class="search">[[field]]</div><div class="submit">[[button]]</div></div>
  <div class="browse"><span class="browse-label">Or browse a category</span><div class="chips">[[chips]]</div></div>
</section>""")

RESULTS_HEAD = with_slots("""
<section class="results-head">
  [[heading]]
  <div class="search-row"><div class="search">[[field]]</div><div class="submit">[[button]]</div></div>
  <div class="filters"><div class="chips">[[chips]]</div><div class="sort">[[sort]]</div></div>
</section>""")

GRID = with_slots("""<div class="grid">[[cards]]</div>""")

CARD = with_slots("""
<article class="p-card{{#sold_out}} sold-out{{/sold_out}}">
  <div class="p-tile">
    {{#badge}}<span class="p-badge {{badge_style}}">{{badge}}</span>{{/badge}}
    [[image]]
  </div>
  <div class="p-name">[[name_btn]]</div>
  <p class="p-blurb">{{summary}}</p>
  {{#stock_note}}<p class="p-stock {{stock_style}}">{{stock_note}}</p>{{/stock_note}}
  <div class="p-foot">
    <div class="p-price-group">
      <div class="p-rating">{{#rating}}<span class="star">★</span> {{rating}} <span class="p-reviews">({{review_count}})</span>{{/rating}}{{^rating}}<span class="p-reviews">No reviews yet</span>{{/rating}}</div>
      <div class="p-price">{{price}}{{#was}}<s>{{was}}</s>{{/was}}</div>
    </div>
    [[add_btn]]
  </div>
</article>""")

NO_RESULTS = with_slots("""
<div class="empty">
  <p class="empty-title">Nothing matches “{{query}}”</p>
  <p class="empty-text">Try a broader word like “audio” or “phone”, or clear the search to see everything.</p>
  [[actions]]
</div>""")

# --------------------------------------------------------------------------
# Product and write review
# --------------------------------------------------------------------------
PRODUCT = with_slots("""
<div class="product-bar">
  <div class="back">[[back]]</div>
  <div class="product-actions">[[review]][[add]]</div>
</div>
<section class="detail">
  <div class="detail-media">
    <div class="detail-tile">
      {{#badge}}<span class="p-badge {{badge_style}}">{{badge}}</span>{{/badge}}
      <img src="{{image_url}}" alt="{{name}}">
    </div>
    [[gallery]]
  </div>
  <div class="detail-copy">
    <h1 class="detail-name">{{name}}</h1>
    <div class="p-rating">{{#rating}}<span class="star">★</span> {{rating}} <span class="p-reviews">({{review_count}})</span>{{/rating}}{{^rating}}<span class="p-reviews">No reviews yet</span>{{/rating}}</div>
    <div class="p-price big">{{price}}{{#was}}<s>{{was}}</s>{{/was}}</div>
    {{#variant_name}}
    <div class="variant-picker">
      <div class="variant-heading"><span>Colour variation</span><b>{{variant_name}}</b></div>
      <div class="variant-swatches {{variant_palette}}">[[variants]]</div>
      {{#variants_pending}}<p class="variant-note">Other colours will be available as their photos are added.</p>{{/variants_pending}}
    </div>
    {{/variant_name}}
    <p class="stock {{stock_style}}">{{stock_label}}</p>
    <p class="detail-about">{{description}}</p>
    <dl class="specs">{{#specs}}<div><dt>{{label}}</dt><dd>{{value}}</dd></div>{{/specs}}</dl>
  </div>
</section>
<section class="reviews-section">
  <div class="reviews-head"><h2 class="section-title">Reviews</h2>{{#rating}}<span>{{rating}} out of 5 from {{review_count}}</span>{{/rating}}</div>
  <div class="review-grid">
    {{#reviews}}
    <article class="review">
      <div class="review-head"><span class="review-stars" aria-label="{{rating}} out of 5 stars">{{stars}}</span><b>{{author}}</b><span class="review-date">{{posted}}</span></div>
      <p>{{comment}}</p>
    </article>
    {{/reviews}}
  </div>
  {{^reviews}}<p class="muted">No reviews yet. Be the first to write one.</p>{{/reviews}}
</section>""")

PRODUCT_GALLERY = with_slots("""
<div class="product-gallery">
  <div class="gallery-controls"><div class="gallery-nav">[[previous]]</div><div class="gallery-dots" aria-label="Choose product image">[[dots]]</div><div class="gallery-nav">[[next]]</div></div>
</div>""")

WRITE_REVIEW = with_slots("""
<section class="sheet narrow">
  <div class="back">[[back]]</div>
  <h1 class="page-title">Write a review</h1>
  <div class="review-product"><img src="{{image_url}}" alt=""><div><p class="rp-name">{{name}}</p><p class="rp-meta">Posting as {{author}}</p></div></div>
  <div class="form">[[comment]]</div>
  <p class="field-label" id="rating-label">Rating</p>
  <div class="star-picker" role="group" aria-labelledby="rating-label">[[stars]]</div>
  [[error]]
  <div class="form-actions">[[post]]</div>
</section>""")

STARS = with_slots("""<div class="stars-row">[[buttons]]<span class="stars-text">{{text}}</span></div>""")

# --------------------------------------------------------------------------
# Basket, checkout, order placed
# --------------------------------------------------------------------------
BASKET_ROW = with_slots("""
<div class="c-row">
  <div class="c-thumb"><img src="{{image_url}}" alt=""></div>
  <div class="c-info"><div class="c-name">{{name}}</div><div class="c-unit">{{unit}} each</div>[[remove]]</div>
  <div class="c-qty">[[minus]]<span class="c-num" aria-label="Quantity">{{qty}}</span>[[plus]]</div>
  <div class="c-line">{{line}}</div>
</div>""")

BASKET = with_slots("""
<section class="sheet">
  <div class="page-head"><h1 class="page-title">Basket</h1>[[total]]</div>
  {{#has_items}}
  <div class="c-rows">[[rows]]</div>
  <dl class="totals">
    <div><dt>Subtotal</dt><dd>{{subtotal}}</dd></div>
    <div><dt>Standard delivery</dt><dd>{{delivery}}</dd></div>
    <div class="grand"><dt>Total</dt><dd>{{total_text}}</dd></div>
  </dl>
  {{#nudge}}<p class="nudge">{{nudge}}</p>{{/nudge}}
  [[error]]
  {{/has_items}}
  {{^has_items}}
  <div class="empty in-sheet">
    <p class="empty-title">Your basket is empty</p>
    <p class="empty-text">Search for something you like and add it to your basket.</p>
  </div>
  {{/has_items}}
  <div class="c-actions">[[actions]]</div>
</section>""")

CHECKOUT = with_slots("""
<section class="sheet wide">
  <div class="page-head"><h1 class="page-title">Checkout</h1>[[total]]</div>
  <div class="checkout">
    <div class="form">
      [[fields]]
      [[error]]
      <div class="c-actions">[[actions]]</div>
    </div>
    <aside class="co-summary">[[summary]]</aside>
  </div>
</section>""")

CHECKOUT_SUMMARY = """
<p class="co-step">Your order</p>
<ul>{{#items}}<li><span>{{name}} <em>× {{qty}}</em></span><span>{{line}}</span></li>{{/items}}</ul>
<dl class="totals compact">
  <div><dt>Subtotal</dt><dd>{{subtotal}}</dd></div>
  <div><dt>Delivery</dt><dd>{{delivery}}</dd></div>
  <div class="grand"><dt>Total</dt><dd>{{total}}</dd></div>
</dl>"""

ORDER_PLACED = with_slots("""
<section class="sheet">
  <div class="page-head"><h1 class="page-title">Order placed</h1><p class="page-total">Total <b>{{total}}</b></p></div>
  <div class="placed">
    <svg class="confirm-mark" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="30"/><path d="M19 33l9 9 17-19"/></svg>
    <h2 class="placed-title">Thanks, {{first_name}}. We've got your order.</h2>
    <dl class="details">
      <div><dt>Order number</dt><dd>{{number}}</dd></div>
      <div><dt>Items</dt><dd>{{items}}</dd></div>
      <div><dt>Delivery</dt><dd>{{delivery}}</dd></div>
      <div><dt>Arrives by</dt><dd>{{arrives}}</dd></div>
      <div><dt>Delivering to</dt><dd>{{address}}</dd></div>
      <div><dt>Paid from</dt><dd>{{paid_from}}</dd></div>
    </dl>
    [[actions]]
  </div>
</section>""")

# --------------------------------------------------------------------------
# Profile
# --------------------------------------------------------------------------
PROFILE = with_slots("""
<section class="sheet">
  <div class="profile-top">
    <div class="avatar" aria-hidden="true">{{initials}}</div>
    <div><h1 class="page-title">Profile</h1><p class="muted">Signed in as {{username}}</p></div>
  </div>
  <dl class="details profile-details">
    <div><dt>Name</dt><dd>{{name}}</dd></div>
    <div><dt>Address</dt><dd>{{address}}</dd></div>
    <div><dt>Email</dt><dd>{{email}}</dd></div>
    <div><dt>Bank details</dt><dd class="bank-summary">{{bank}}</dd></div>
  </dl>
  <h2 class="section-title spaced">Your orders</h2>
  {{#orders}}<div class="order-row">[[number]]<span>{{placed}}</span><span>{{items}}</span><b>{{total}}</b></div>{{/orders}}
  {{^orders}}<p class="muted">No orders yet. They'll show here after you check out.</p>{{/orders}}
  <div class="c-actions">[[actions]]</div>
</section>""")

PROFILE_EDIT = with_slots("""
<section class="sheet">
  <div class="profile-top">
    <div class="avatar" aria-hidden="true">{{initials}}</div>
    <div><h1 class="page-title">Edit profile</h1><p class="muted">Signed in as {{username}}</p></div>
  </div>
  <div class="form">[[fields]]</div>
  <p class="muted">Leave both bank fields blank to remove saved bank details.</p>
  [[error]]
  <div class="c-actions">[[actions]]</div>
</section>""")

ORDER_DETAILS = with_slots("""
<section class="sheet">
  <div class="back">[[back]]</div>
  <div class="page-head"><h1 class="page-title">Order details</h1><span>{{number}}</span></div>
  <p class="muted">Placed {{placed}}</p>
  <div class="order-detail-items">
    {{#items}}
    <div class="order-detail-item">
      <div class="order-detail-product"><img src="{{image_url}}" alt=""><div><b>{{name}}</b><span>Qty {{quantity}} · {{unit_price}} each</span></div></div>
      <b>{{line_total}}</b>
    </div>
    {{/items}}
  </div>
  <dl class="totals order-detail-totals">
    <div><dt>Subtotal</dt><dd>{{subtotal}}</dd></div>
    <div><dt>Delivery</dt><dd>{{delivery_cost}}</dd></div>
    <div class="grand"><dt>Total</dt><dd>{{total}}</dd></div>
  </dl>
  <dl class="details order-detail-info">
    <div><dt>Delivery option</dt><dd>{{delivery}}</dd></div>
    <div><dt>Arrives by</dt><dd>{{arrives}}</dd></div>
    <div><dt>Delivering to</dt><dd>{{address}}</dd></div>
    <div><dt>Paid from</dt><dd>{{paid_from}}</dd></div>
  </dl>
</section>""")
