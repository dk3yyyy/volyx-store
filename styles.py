"""CSS styles and SVG icons for the store."""
from urllib.parse import quote

INK = "#151A24"

FONT_URL = "https://fonts.googleapis.com/css2?family=Google+Sans+Flex:opsz,wght@6..144,400..800&display=swap"

ICONS = {
    "__HOME_ICON__": "<path d='M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z'/>",
    "__PROFILE_ICON__": "<circle cx='12' cy='8' r='4'/><path d='M4 21a8 8 0 0 1 16 0'/>",
    "__BASKET_ICON__": "<path d='M3 10h18l-1.7 8.6a2 2 0 0 1-2 1.4H6.7a2 2 0 0 1-2-1.4z'/><path d='M8 10l3-6M16 10l-3-6'/>",
    "__SEARCH_ICON__": "<circle cx='11' cy='11' r='7'/><path d='M20 20l-3.5-3.5'/>",
    "__BACK_ICON__": "<path d='M15 5l-7 7 7 7'/>",
}


def icon_url(paths, colour=INK):
    """Wrap SVG paths in an <svg> and return it as a CSS url() value."""
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='{colour}' "
           f"stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'>{paths}</svg>")
    return f'url("data:image/svg+xml,{quote(svg)}")'


CSS = r"""
:root{
  color-scheme:light;
  --bg:#EDF0F4; --raised:#F8F9FB; --ink:#151A24; --ink-2:#4B5466; --ink-3:#7C8596;
  --line:#D6DBE3; --accent:#E7EEE5; --accent-hover:#D7E2D3; --accent-ink:#4F6849; --accent-line:#B8C8B2;
  --sale:#E0334E; --star:#E5A00D; --accent-contrast:#263728; --field:#fff; --placeholder:#A0A8B6;
  --focus-ring:rgba(79,104,73,.18);
  --error-bg:#FDECEE; --error-ink:#A61B2B; --success-bg:#E6F4EA; --success-ink:#166534;
  --stock-low:#B45309; --stock-ok:#15803D; --empty-star:#C5CBD5;
  --badge-bg:rgba(255,255,255,.85); --badge-ink:#151A24; --button-dark-hover:#2C3445;
  --nav-surface:rgba(248,249,251,.97);
  --hero-bg:#151A24; --hero-text:#EEF1F6; --hero-muted:#AEB6C4; --hero-label:#8A93A4;
  --auth-art-bg:#fff; --auth-art-ink:#4B5466;
  --font:"Google Sans Flex", ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
}
html,body{background:var(--bg)}
body{font-family:var(--font); color:var(--ink); font-size:16px; -webkit-font-smoothing:antialiased}
.pywebio{padding-top:0}
#output-container.container{max-width:1240px; padding:0 24px}
.footer{display:none}
.markdown-body{font-size:16px; line-height:1.5}
.markdown-body p{margin:0}
.form-text:empty{display:none}
.markdown-body dl dt,.markdown-body dl dd{padding:0}
button{margin-bottom:0}
.markdown-body img{background-color:transparent; max-width:100%}
img{animation:none}
.muted{color:var(--ink-3)}

/* ---------- buttons ---------- */
.btn{font-family:var(--font); font-weight:600; border-radius:999px; padding:.6rem 1.25rem; font-size:.9375rem;
     line-height:1.2; box-shadow:none!important; transition:background-color .15s, border-color .15s, color .15s}
.btn-sm{padding:.45rem .95rem; font-size:.875rem}
.btn-primary{background:var(--accent); border-color:var(--accent); color:var(--accent-contrast)}
.btn-primary:hover,.btn-primary:active{background:var(--accent-hover)!important; border-color:var(--accent-hover)!important}
.btn-dark{background:var(--ink); border-color:var(--ink); color:var(--bg)}
.btn-dark:hover{background:var(--button-dark-hover); border-color:var(--button-dark-hover); color:var(--bg)}
.btn-light{background:transparent; border:1px solid var(--line); color:var(--ink)}
.btn-light:hover{background:var(--raised); border-color:var(--line)}
.btn-secondary{background:transparent; border:1px solid currentColor; color:inherit}
.btn-secondary:hover{background:rgba(127,137,155,.12); color:inherit}
.btn:focus-visible{outline:2px solid var(--accent-ink); outline-offset:3px}
.btn-link{color:var(--ink); padding:0; font-weight:500; border:0; text-align:left}
.btn-link:hover{color:var(--accent-ink); text-decoration:none}
.btn:disabled{opacity:.5; cursor:not-allowed}
.btn-light:disabled{background:transparent; border-color:var(--line); color:var(--ink)}
.back .btn{padding-left:2.1rem; background:transparent __BACK_ICON__ no-repeat 12px center / 16px}

/* ---------- navigation ---------- */
.topnav{display:flex; align-items:center; justify-content:space-between; gap:16px; padding:18px 0}
.logo-slot .btn{display:flex; align-items:center; gap:8px; padding:0; border:0; background:none; color:var(--ink);
      font-weight:800; font-size:1.625rem; font-stretch:125%; letter-spacing:-.04em}
.logo-slot .btn::before{content:"V"; display:grid; place-items:center; width:34px; height:34px; border-radius:10px;
      background:var(--ink); color:var(--bg); font-size:1.1rem; font-stretch:100%; letter-spacing:0}
.tabs{display:flex; gap:6px}
.tab{position:relative}
.tab .btn{border:1px solid transparent; color:var(--ink-2); padding:.55rem 1rem .55rem 2.5rem;
      background:transparent no-repeat 13px center / 19px}
.tab-home .btn{background-image:__HOME_ICON__}
.tab-profile .btn{background-image:__PROFILE_ICON__}
.tab-basket .btn{background-image:__BASKET_ICON__}
.tab.active .btn{background-color:var(--raised); border-color:var(--line); color:var(--ink)}
.tab-count{position:absolute; top:-5px; right:-5px; min-width:21px; height:21px; padding:0 6px; border-radius:999px;
      background:var(--accent); color:var(--accent-contrast); font-size:.75rem; font-weight:700; display:grid; place-items:center;
      pointer-events:none; font-variant-numeric:tabular-nums; animation:bump .35s ease-out}
@keyframes bump{0%{transform:scale(.4)}60%{transform:scale(1.25)}100%{transform:scale(1)}}

/* ---------- headings and panels ---------- */
.brand{font-weight:800; font-size:1.625rem; font-stretch:125%; letter-spacing:-.04em; display:flex; align-items:center; gap:8px}
.brand-mark{display:grid; place-items:center; width:34px; height:34px; border-radius:10px; background:var(--ink); color:var(--bg);
      font-size:1.1rem; font-stretch:100%; letter-spacing:0}
.markdown-body .page-title{font-size:2.25rem; font-weight:800; font-stretch:118%; letter-spacing:-.035em; margin:0; padding:0; border:0; line-height:1.1}
.markdown-body .section-title{font-size:1.375rem; font-weight:800; font-stretch:112%; letter-spacing:-.025em; margin:0; padding:0; border:0}
.markdown-body .section-title.spaced{margin:32px 0 6px}
.heading{display:flex; align-items:baseline; gap:14px; flex-wrap:wrap}
.heading span{color:var(--ink-3); font-size:.9375rem; font-variant-numeric:tabular-nums}
.page-head{display:flex; align-items:baseline; justify-content:space-between; gap:16px; flex-wrap:wrap; margin-bottom:14px}
.markdown-body .page-total{font-size:1.0625rem; color:var(--ink-2)}
.page-total b{color:var(--ink); font-size:1.375rem; font-variant-numeric:tabular-nums; margin-left:4px}
.sheet{max-width:820px; margin:8px auto 0; background:var(--raised); border-radius:28px; padding:36px 40px}
.sheet.wide{max-width:1040px}
.sheet.narrow{max-width:640px}
.sheet .back{margin:-8px 0 14px -10px}

/* ---------- forms ---------- */
.form .form-group{margin-bottom:14px}
.form label{font-size:.8125rem; font-weight:600; color:var(--ink-2); margin-bottom:4px}
.form .form-control{height:46px; border-radius:12px; border:1px solid var(--line); background:var(--field); font-size:.9375rem; color:var(--ink)}
.login-password{position:relative}
.login-password .form-control{padding-right:84px}
.login-password .btn-link{position:absolute; z-index:2; right:14px; top:30px; min-width:52px; height:40px; margin:0; padding:0 4px; text-align:center}
.form textarea.form-control{height:auto; min-height:132px; padding-top:10px; line-height:1.5}
.form-control::placeholder{color:var(--placeholder)}
.form .form-control:focus,.search .form-control:focus,.sort select.form-control:focus{border-color:var(--accent);
      box-shadow:0 0 0 3px var(--focus-ring); background-color:var(--field)}
.markdown-body .form-error{color:var(--error-ink); background:var(--error-bg); border-radius:12px; padding:10px 14px; font-size:.9rem; font-weight:500; margin:2px 0 14px}
.markdown-body .form-notice{color:var(--success-ink); background:var(--success-bg); border-radius:12px; padding:10px 14px; font-size:.9rem; font-weight:500; margin:0 0 14px}
.markdown-body .field-label{font-size:.8125rem; font-weight:600; color:var(--ink-2); margin:4px 0 4px}
.form-actions{display:flex; justify-content:flex-end; margin-top:8px}

/* ---------- log in, register, reset ---------- */
.auth{display:grid; grid-template-columns:1fr 1fr; min-height:calc(100vh - 48px); margin:24px 0; background:var(--raised);
      border-radius:32px; overflow:hidden}
.auth-art{position:relative; background:var(--auth-art-bg); display:grid; place-items:center; padding:40px 32px 120px}
.auth-art img{position:relative; width:min(760px,100%); animation:rise 1s cubic-bezier(.2,.7,.2,1) both}
.auth-art .hero-glow,.auth-art .hero-shadow{display:none}
.markdown-body .auth-tagline{position:absolute; left:32px; right:32px; bottom:44px; color:var(--auth-art-ink); font-size:1.125rem; max-width:38ch; line-height:1.45}
.auth-panel{padding:56px 48px; display:flex; flex-direction:column; justify-content:center; max-width:480px; width:100%; margin:0 auto}
.markdown-body .auth-title{font-size:2.5rem; font-weight:800; font-stretch:122%; letter-spacing:-.04em; margin:36px 0 6px; padding:0; border:0; line-height:1.05}
.markdown-body .auth-intro{color:var(--ink-2); margin-bottom:22px}
.auth .submit .btn{width:100%; height:48px; margin-top:4px}
.auth-links{display:flex; justify-content:space-between; gap:12px; margin-top:18px}
.auth-links > div{display:contents}
.auth-links .btn-link{font-size:.9375rem; font-weight:600}
.markdown-body .auth-hint{margin-top:28px; padding:12px 14px; border-radius:12px; background:var(--bg); color:var(--ink-2); font-size:.875rem}

/* ---------- home ---------- */
.hero{--hero-bg:#fff; --hero-text:#172033; --hero-muted:#536078; --hero-label:#748097; --hero-line:#E4E8EF;
      display:grid; grid-template-columns:1.05fr 1fr; background:var(--hero-bg); color:var(--hero-text);
      border:1px solid #E3E8EF; border-radius:32px; overflow:hidden; min-height:440px;
      box-shadow:0 20px 60px -44px rgba(25,42,70,.28)}
.hero-copy{padding:56px 0 56px 60px; display:flex; flex-direction:column; justify-content:center; gap:22px}
.markdown-body .hero-title{font-size:clamp(3rem,6.4vw,5.5rem); font-stretch:125%; font-weight:800; letter-spacing:-.045em;
      line-height:.92; margin:0; padding:0; border:0; color:var(--hero-text)}
.markdown-body .hero-lede{font-size:1.1875rem; color:var(--hero-muted); max-width:30ch; line-height:1.45}
.markdown-body .hero-specs{display:flex; gap:36px; margin:6px 0 0; padding-top:22px; border-top:1px solid var(--hero-line)}
.hero-specs div{display:flex; flex-direction:column-reverse}
.markdown-body .hero-specs dt{font-size:.8125rem; font-weight:500; color:var(--hero-label); margin:0; font-style:normal}
.markdown-body .hero-specs dd{font-size:1.75rem; font-weight:700; font-stretch:112%; letter-spacing:-.02em; margin:0; color:var(--hero-text)}
.hero-buy{display:flex; align-items:center; flex-wrap:wrap; gap:12px; margin-top:6px}
.hero-price{font-size:1.25rem; font-weight:600; margin-right:10px; font-variant-numeric:tabular-nums}
.hero-actions{display:flex; align-items:center; gap:12px}
.hero-actions > div{display:contents}
.hero-buy .btn-secondary{color:var(--hero-text); border-color:#C9D1DF}
.hero-buy .btn-secondary:hover{background:var(--accent); border-color:var(--accent-line)}
.hero-stage{position:relative; display:grid; place-items:center; padding:24px}
.hero-glow{position:absolute; width:min(460px,90%); aspect-ratio:1; border-radius:50%;
      background:radial-gradient(circle, rgba(220,231,247,.56) 0%, rgba(238,242,248,.26) 48%, rgba(255,255,255,0) 72%)}
.hero-stage img{position:relative; width:min(380px,92%); height:auto; animation:rise 1s cubic-bezier(.2,.7,.2,1) both}
.hero-shadow{position:absolute; bottom:9%; width:52%; height:28px; border-radius:50%;
      background:radial-gradient(closest-side, rgba(0,0,0,.55), rgba(0,0,0,0))}
@keyframes rise{from{transform:translateY(36px); opacity:0} to{transform:none; opacity:1}}

.search-panel{margin-top:24px; background:var(--raised); border-radius:28px; padding:30px 36px}
.search-row{display:flex; gap:10px; margin-top:12px}
.search-row .search{flex:1; min-width:0}
.search .form-group{margin:0}
.search .form-control{height:48px; border-radius:999px; border:1px solid var(--line); background:var(--field) __SEARCH_ICON__ no-repeat 16px center / 18px;
      padding-left:44px; font-size:.9375rem; color:var(--ink)}
.search-row .submit .btn{height:48px; padding:0 1.6rem}
.browse{display:flex; align-items:center; gap:10px 14px; flex-wrap:wrap; margin-top:18px}
.browse-label{color:var(--ink-3); font-size:.875rem}
.chips{min-width:0; max-width:100%}
.chips > div{display:flex; flex-wrap:wrap; column-gap:8px; row-gap:12px}
.chips .btn{margin:0!important}

.markdown-body ul.perks{list-style:none; padding:0; margin:28px 0 0; display:grid; grid-template-columns:repeat(3,1fr); gap:16px}
.perks li{display:flex; align-items:center; gap:12px; color:var(--ink-2); font-size:.9375rem; margin:0}
.perks li + li{margin:0}
.perks b{color:var(--ink); font-weight:600}
.perks svg{width:22px; height:22px; flex:none; fill:none; stroke:var(--ink); stroke-width:1.6; stroke-linecap:round; stroke-linejoin:round}
.site-foot{margin:80px 0 40px; padding-top:28px; border-top:1px solid var(--line); display:flex; align-items:center; justify-content:space-between; gap:16px; flex-wrap:wrap; color:var(--ink-3); font-size:.875rem}
.brand.small{font-size:1.125rem; color:var(--ink)}
.brand.small .brand-mark{width:26px; height:26px; border-radius:8px; font-size:.85rem}

/* ---------- search results ---------- */
.results-head{display:flex; flex-direction:column; gap:16px; margin-top:8px}
.results-head .search-row{margin-top:0}
.filters{display:flex; align-items:center; justify-content:space-between; gap:16px; flex-wrap:wrap}
.chips .btn-dark{pointer-events:none}
.sort .form-group{margin:0}
.sort select.form-control{height:40px; border-radius:999px; border:1px solid var(--line); background-color:var(--raised);
      font-size:.875rem; font-weight:500; color:var(--ink); padding:0 2.2rem 0 1rem; cursor:pointer; min-width:190px}
.grid{display:grid; grid-template-columns:repeat(auto-fill, minmax(240px,1fr)); gap:44px 24px; margin-top:32px}
.p-card{display:flex; flex-direction:column; min-width:0}
.p-tile{position:relative; aspect-ratio:1/1; border-radius:22px; margin-bottom:16px; overflow:hidden}
.p-tile img{cursor:pointer; transition:transform .25s ease}
.p-tile img:hover{transform:scale(1.03)}
.p-tile img,.detail-tile img,.c-thumb img,.review-product img{width:100%; height:100%; object-fit:cover; display:block}
.p-card.sold-out .p-tile img{opacity:.55; filter:grayscale(.5)}
.p-badge{position:absolute; z-index:1; top:14px; left:14px; font-size:.75rem; font-weight:600; padding:5px 11px; border-radius:999px;
      background:var(--badge-bg); color:var(--badge-ink); pointer-events:none}
.p-badge.sale{background:var(--sale); color:var(--accent-contrast)}
.p-name .btn-link{font-size:1.125rem; font-weight:700; font-stretch:108%; letter-spacing:-.015em; color:var(--ink)}
.p-name .btn-link:hover{color:var(--accent-ink)}
.markdown-body .p-blurb{color:var(--ink-2); font-size:.9375rem; line-height:1.45; margin:4px 0 8px}
.p-rating{min-height:1.25em; font-size:.875rem; color:var(--ink); font-weight:600; font-variant-numeric:tabular-nums}
.p-rating .star{color:var(--star)}
.p-reviews{color:var(--ink-3); font-weight:400}
.markdown-body .p-stock{font-size:.8125rem; font-weight:600; margin-top:6px}
.p-stock.low,.stock.low{color:var(--stock-low)}
.p-stock.out,.stock.out{color:var(--sale)}
.stock.ok{color:var(--stock-ok)}
.p-foot{display:flex; align-items:center; justify-content:space-between; gap:12px; margin-top:auto; padding-top:14px}
.p-foot .btn{white-space:nowrap; flex-shrink:0}
.p-price-group{display:flex; flex-direction:column; align-items:flex-start; gap:3px}
.p-price{font-size:1.25rem; font-weight:700; font-variant-numeric:tabular-nums; letter-spacing:-.01em}
.p-price s{color:var(--ink-3); font-weight:500; font-size:.9375rem; margin-left:8px}
.p-price.big{font-size:1.875rem; margin-top:4px}
.empty{padding:72px 24px; text-align:center; display:flex; flex-direction:column; align-items:center; gap:10px}
.empty.in-sheet{padding:40px 12px 20px}
.markdown-body .empty-title{font-size:1.375rem; font-weight:700; font-stretch:110%}
.markdown-body .empty-text{color:var(--ink-2); max-width:44ch; margin-bottom:10px}

/* ---------- product ---------- */
.product-bar{display:flex; align-items:center; justify-content:space-between; gap:12px; flex-wrap:wrap; padding:4px 0 20px}
.product-actions{display:flex; gap:10px; flex-wrap:wrap}
.product-actions > div{display:contents}
.detail{display:grid; grid-template-columns:1fr 1fr; gap:48px; align-items:start}
.detail-tile{position:relative; aspect-ratio:1/1; border-radius:28px; overflow:hidden}
.detail-copy{display:flex; flex-direction:column; gap:10px; padding-top:8px}
.variant-picker{margin:4px 0}
.detail-media{min-width:0}
.product-gallery{margin-top:18px}
.gallery-controls{display:flex; justify-content:center; align-items:center; gap:18px}
.gallery-nav,.gallery-dots{display:flex; align-items:center}
.gallery-nav > div,.gallery-dots > div{display:contents}
.gallery-nav .btn{display:grid; place-items:center; width:46px; height:46px; padding:0!important; border:0!important; border-radius:50%!important; background:#e8e8eb!important; color:#55565b!important; font-size:2rem!important; font-weight:400; line-height:1!important; box-shadow:none!important}
.gallery-dots{gap:0; min-height:46px; padding:0 10px; border-radius:24px; background:#e8e8eb}
.gallery-dots .btn{min-width:32px; height:36px; padding:0 7px!important; border:0!important; background:transparent!important; color:#8a8b90!important; font-size:.7rem!important; line-height:1!important; box-shadow:none!important}
.gallery-dots .btn.btn-dark{color:#2c2d31!important}
.variant-heading{display:flex; align-items:baseline; justify-content:space-between; gap:16px; font-size:.9375rem}
.variant-heading span{color:var(--ink-2)}
.variant-heading b{color:var(--ink); font-weight:600}
.variant-swatches .btn-group{display:flex; flex-wrap:wrap; gap:14px; margin:4px 0 0 4px}
.variant-swatches .btn{display:grid; place-items:center; width:42px; height:42px; flex:none; padding:0!important;
      border:0!important; border-radius:50%!important; background:transparent!important; color:transparent!important;
      font-size:0!important; line-height:1!important; box-shadow:none!important}
.variant-swatches .btn::before{content:""; display:block; width:34px; height:34px; border:1px solid rgba(21,26,36,.12); border-radius:50%}
.variant-swatches.sony .btn:nth-of-type(1)::before{background:#D3C4C4}
.variant-swatches.sony .btn:nth-of-type(2)::before{background:#888A7C}
.variant-swatches.sony .btn:nth-of-type(3)::before{background:#1C1C7F}
.variant-swatches.sony .btn:nth-of-type(4)::before{background:#A59D94}
.variant-swatches.sony .btn:nth-of-type(5)::before{background:#202125}
.variant-swatches.sony .btn:nth-of-type(6)::before{background:#C6C7C7}
.variant-swatches.iphone .btn:nth-of-type(1)::before{background:#202125}
.variant-swatches.iphone .btn:nth-of-type(2)::before{background:#9BB8D6}
.variant-swatches.iphone .btn:nth-of-type(3)::before{background:#D2D1CE}
.variant-swatches.iphone .btn:nth-of-type(4)::before{background:#74283A}
.variant-swatches.iphone-air .btn:nth-of-type(1)::before{background:#252629}
.variant-swatches.iphone-air .btn:nth-of-type(2)::before{background:#F0EFEA}
.variant-swatches.iphone-air .btn:nth-of-type(3)::before{background:#C9B68B}
.variant-swatches.iphone-air .btn:nth-of-type(4)::before{background:#A9C8E7}
.variant-swatches.iphone-duo .btn:nth-of-type(1)::before{background:#202B3D}
.variant-swatches.iphone-duo .btn:nth-of-type(2)::before{background:#EEEDE8}
.variant-swatches.mx-keys .btn:nth-of-type(1)::before{background:#343638}
.variant-swatches.mx-keys .btn:nth-of-type(2)::before{background:#D9DADC}
.variant-swatches.ps5-yotei .btn:nth-of-type(1)::before{background:#C9A552}
.variant-swatches.ps5-yotei .btn:nth-of-type(2)::before{background:#292B31}
.variant-swatches.fujifilm-x100vi .btn:nth-of-type(1)::before{background:#252629}
.variant-swatches.fujifilm-x100vi .btn:nth-of-type(2)::before{background:#C9CDD3}
.variant-swatches.watch12 .btn:nth-of-type(1)::before{background:#80694F}
.variant-swatches.watch12 .btn:nth-of-type(2)::before{background:#D6C49E}
.variant-swatches.watch12 .btn:nth-of-type(3)::before{background:#252629}
.variant-swatches.watch12 .btn:nth-of-type(4)::before{background:#85878A}
.variant-swatches.watch12 .btn:nth-of-type(5)::before{background:#B7B4AD}
.variant-swatches.watch12 .btn:nth-of-type(6)::before{background:#C6A456}
.variant-swatches.watch12 .btn:nth-of-type(7)::before{background:#243C61}
.variant-swatches.watch12 .btn:nth-of-type(8)::before{background:#EFE9DC}
.variant-swatches.watch12 .btn:nth-of-type(9)::before{background:#D42E36}
.variant-swatches.ipad-air-m5 .btn:nth-of-type(1)::before{background:#8FB9E8}
.variant-swatches.ipad-air-m5 .btn:nth-of-type(2)::before{background:#A49AE5}
.variant-swatches.ipad-air-m5 .btn:nth-of-type(3)::before{background:#6F7175}
.variant-swatches.ipad-air-m5 .btn:nth-of-type(4)::before{background:#F1E7D5}
.variant-swatches.default .btn:nth-of-type(1)::before{background:#27292E}
.variant-swatches.default .btn:nth-of-type(2)::before{background:#C9CDD3}
.variant-swatches.jbl-flip7 .btn:nth-of-type(1)::before{background:#27292D}
.variant-swatches.jbl-flip7 .btn:nth-of-type(2)::before{background:#1667C2}
.variant-swatches.jbl-flip7 .btn:nth-of-type(3)::before{background:#27292D; box-shadow:inset 0 0 0 5px #D9A42E}
.variant-swatches.jbl-flip7 .btn:nth-of-type(4)::before{background:#E99AB2}
.variant-swatches.jbl-flip7 .btn:nth-of-type(5)::before{background:#7742A8}
.variant-swatches.jbl-flip7 .btn:nth-of-type(6)::before{background:#D83B3B}
.variant-swatches.jbl-flip7 .btn:nth-of-type(7)::before{background:#C9B18E}
.variant-swatches.jbl-flip7 .btn:nth-of-type(8)::before{background:#6D7852}
.variant-swatches.jbl-flip7 .btn:nth-of-type(9)::before{background:#32B9C4}
.variant-swatches.jbl-flip7 .btn:nth-of-type(10)::before{background:#F5F5F3}
.variant-swatches .btn-primary{outline:0}
.variant-swatches .btn-primary::before{box-shadow:0 0 0 2px var(--raised), 0 0 0 4px var(--accent-ink)}
.variant-swatches .btn:disabled{opacity:.38; cursor:not-allowed}
.markdown-body .variant-note{margin-top:12px; color:var(--ink-3); font-size:.8125rem}
.markdown-body .detail-name{font-size:clamp(2rem,3.6vw,2.75rem); font-weight:800; font-stretch:122%; letter-spacing:-.045em; margin:0; padding:0; border:0; line-height:1}
.markdown-body .stock{font-size:.875rem; font-weight:600}
.markdown-body .detail-about{color:var(--ink-2); line-height:1.6; margin:6px 0 4px; max-width:60ch}
.markdown-body dl.specs{margin:6px 0 0; border-top:1px solid var(--line)}
.specs div,.details div{display:flex; justify-content:space-between; gap:16px; padding:11px 0; border-bottom:1px solid var(--line); font-size:.9375rem}
.markdown-body .specs dt,.markdown-body .details dt{font-weight:500; color:var(--ink-3); margin:0; font-style:normal; flex:none}
.markdown-body .specs dd,.markdown-body .details dd{margin:0; font-weight:600; text-align:right}
.reviews-section{margin-top:56px}
.reviews-head{display:flex; align-items:baseline; gap:14px; flex-wrap:wrap; margin-bottom:16px}
.reviews-head span{color:var(--ink-3); font-size:.9375rem}
.review-grid{display:grid; grid-template-columns:repeat(auto-fill, minmax(300px,1fr)); gap:16px}
.review{background:var(--raised); border-radius:18px; padding:16px 18px}
.review-head{display:flex; align-items:baseline; gap:10px; flex-wrap:wrap; font-size:.875rem}
.review-stars{color:var(--star); letter-spacing:1px}
.review-date{color:var(--ink-3); margin-left:auto; font-variant-numeric:tabular-nums}
.markdown-body .review p{margin:6px 0 0; color:var(--ink-2); font-size:.9375rem; line-height:1.5}

/* ---------- write review ---------- */
.review-product{display:flex; align-items:center; gap:16px; padding:14px; background:var(--bg); border-radius:18px; margin:16px 0 22px}
.review-product img{width:72px; height:72px; border-radius:14px; flex:none}
.markdown-body .rp-name{font-weight:700; font-stretch:106%}
.markdown-body .rp-meta{color:var(--ink-3); font-size:.875rem}
.stars-row{display:flex; align-items:center; gap:12px; margin-bottom:16px}
.stars-row > div:first-child{display:flex; gap:2px}
.star-picker .btn{font-size:0; line-height:1; padding:0 2px; border:0; background:transparent!important; color:var(--empty-star); margin:0!important}
.star-picker .btn::before{content:"★"; font-size:2rem; line-height:1}
.star-picker .btn-warning{color:var(--star)}
.star-picker .btn:hover{color:var(--star)}
.stars-text{color:var(--ink-2); font-size:.9375rem}

/* ---------- basket, checkout, order ---------- */
.c-row{display:grid; grid-template-columns:72px 1fr auto 104px; gap:18px; align-items:center; padding:14px 0; border-bottom:1px solid var(--line)}
.c-thumb{width:72px; height:72px; border-radius:16px; overflow:hidden}
.c-name{font-weight:700; font-stretch:105%}
.c-unit{color:var(--ink-3); font-size:.875rem; font-variant-numeric:tabular-nums}
.c-info .btn-link{font-size:.8125rem; color:var(--ink-3); margin-top:2px}
.c-info .btn-link:hover{color:var(--sale)}
.c-qty{display:flex; align-items:center; gap:10px}
.c-qty .btn{width:34px; height:34px; padding:0; font-size:1.05rem; line-height:1}
.c-num{min-width:18px; text-align:center; font-weight:600; font-variant-numeric:tabular-nums}
.c-line{text-align:right; font-weight:700; font-variant-numeric:tabular-nums}
.markdown-body dl.totals{margin:18px 0 0 auto; max-width:320px}
.totals div{display:flex; justify-content:space-between; padding:5px 0; font-size:.9375rem; color:var(--ink-2)}
.markdown-body .totals dt{font-weight:400; margin:0; font-style:normal}
.markdown-body .totals dd{margin:0; font-variant-numeric:tabular-nums}
.totals .grand{color:var(--ink); font-size:1.125rem; font-weight:700; border-top:1px solid var(--line); margin-top:6px; padding-top:12px}
.markdown-body .totals .grand dt{font-weight:700}
.markdown-body .nudge{text-align:right; color:var(--accent-ink); font-size:.875rem; font-weight:500; margin-top:6px}
.c-actions{display:flex; justify-content:flex-end; gap:10px; margin-top:22px; flex-wrap:wrap}
.c-actions > div{display:contents}
.checkout{display:grid; grid-template-columns:1.35fr 1fr; gap:32px; align-items:start}
.co-summary{background:var(--bg); border-radius:20px; padding:20px 22px}
.markdown-body .co-step{font-weight:700; font-stretch:108%; font-size:1.0625rem; margin-bottom:8px}
.markdown-body .co-summary ul{list-style:none; padding:0; margin:0}
.co-summary li{display:flex; justify-content:space-between; gap:12px; font-size:.9375rem; padding:6px 0; margin:0}
.co-summary li + li{margin:0}
.co-summary em{font-style:normal; color:var(--ink-3)}
.markdown-body dl.totals.compact{max-width:none; margin-top:10px}
.placed{display:flex; flex-direction:column; align-items:center; gap:16px; padding:16px 0 4px; text-align:center}
.markdown-body .placed-title{font-size:1.625rem; font-weight:800; font-stretch:115%; letter-spacing:-.03em; margin:0; padding:0; border:0}
.placed .details{width:100%; max-width:540px; text-align:left; margin:4px 0 8px; border-top:1px solid var(--line)}
.confirm-mark{width:64px; height:64px}
.confirm-mark circle{fill:var(--accent)}
.confirm-mark path{fill:none; stroke:var(--accent-contrast); stroke-width:5; stroke-linecap:round; stroke-linejoin:round;
      stroke-dasharray:44; stroke-dashoffset:44; animation:draw .5s .15s ease-out forwards}
@keyframes draw{to{stroke-dashoffset:0}}

/* ---------- profile ---------- */
.profile-top{display:flex; align-items:center; gap:20px; margin-bottom:22px}
.avatar{width:88px; height:88px; border-radius:50%; background:var(--accent); color:var(--accent-contrast); display:grid; place-items:center;
      font-size:2rem; font-weight:800; font-stretch:115%; flex:none}
.markdown-body dl.details{margin:0; border-top:1px solid var(--line)}
.markdown-body dl.profile-details > div{display:grid; grid-template-columns:minmax(100px,22%) minmax(0,1fr); align-items:start; gap:12px 24px}
.markdown-body dl.profile-details dd{min-width:0; overflow-wrap:anywhere; line-height:1.45}
.markdown-body dl.profile-details dd.bank-summary{white-space:pre-line}
.order-row{display:grid; grid-template-columns:auto 1fr auto auto; gap:16px; padding:12px 0; border-bottom:1px solid var(--line);
      font-size:.9375rem; font-variant-numeric:tabular-nums}
.order-row span{color:var(--ink-2)}
.order-row .btn-link{font-size:inherit; font-weight:600; color:var(--accent-ink); text-align:left}
.order-row .btn-link:hover{text-decoration:underline}
.order-detail-items{margin-top:20px; border-top:1px solid var(--line)}
.order-detail-item{display:flex; justify-content:space-between; align-items:center; gap:16px; padding:14px 0; border-bottom:1px solid var(--line)}
.order-detail-product{display:flex; align-items:center; gap:16px; min-width:0}
.order-detail-product img{width:72px; height:72px; flex:none; object-fit:cover; border-radius:14px; background:var(--bg)}
.order-detail-product > div{display:flex; flex-direction:column; gap:4px; min-width:0}
.order-detail-item span{color:var(--ink-3); font-size:.875rem}
.markdown-body dl.order-detail-totals{margin-top:16px; margin-bottom:28px}
.markdown-body dl.order-detail-info{margin:0; border-top:1px solid var(--line)}

/* ---------- toast ---------- */
.toastify{background:var(--ink); color:var(--bg); border-radius:999px; font-family:var(--font); font-weight:500; font-size:.9375rem; padding:12px 22px;
      box-shadow:0 14px 36px -12px rgba(21,26,36,.5); cursor:pointer}
.toastify.toastify-center{width:fit-content; max-width:min(560px, calc(100% - 32px))}

/* ---------- smaller screens ---------- */
@media (max-width: 900px){
  .hero,.detail,.checkout,.auth{grid-template-columns:1fr}
  .hero-copy{padding:44px 32px 8px}
  .hero-stage{order:-1; min-height:0; padding:24px}
  .auth-art{display:none}
  .auth{min-height:0}
  .markdown-body ul.perks{grid-template-columns:1fr; gap:12px}
}
@media (max-width: 600px){
  #output-container.container{padding:0 16px}
  .pywebio{padding-bottom:88px}
  .topnav{padding:14px 0}
  .tabs{position:fixed; z-index:50; left:0; right:0; bottom:0; justify-content:space-around; gap:0;
        background:var(--nav-surface); border-top:1px solid var(--line); padding:6px 8px 10px}
  .tab .btn{display:flex; flex-direction:column; padding:30px 18px 2px; font-size:.75rem; border-radius:14px;
        background-position:center 7px; background-size:21px}
  .tab.active .btn{background-color:var(--accent); border-color:var(--accent-line); color:var(--accent-ink); font-weight:700}
  .tab-count{top:0; right:6px}
  .auth{margin:16px 0; border-radius:24px}
  .auth-panel{padding:36px 24px}
  .hero{border-radius:24px}
  .hero-copy{padding:12px 24px 32px}
  .hero-stage{padding:18px 24px 0}
  .hero-stage img{width:min(380px,84%)}
  .markdown-body .hero-specs{display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:14px 8px}
  .markdown-body .hero-specs dd{font-size:clamp(.875rem,3.7vw,1.125rem); white-space:nowrap}
  .markdown-body .hero-specs dt{font-size:.75rem}
  .hero-buy{display:flex; flex-direction:column; align-items:stretch; gap:12px}
  .hero-price{align-self:flex-end; margin:0; text-align:right}
  .hero-actions{display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:10px}
  .hero-actions .btn{width:100%; padding:.6rem .35rem!important; font-size:.9rem; white-space:nowrap}
  .search-panel{padding:24px 20px; border-radius:24px}
  .browse{align-items:stretch}
  .browse .chips{flex:1 1 100%; width:100%}
  .chips{overflow-x:auto; overflow-y:hidden; scrollbar-width:none; -webkit-overflow-scrolling:touch}
  .chips::-webkit-scrollbar{display:none}
  .chips > div{flex-wrap:nowrap; width:max-content; min-width:max-content; gap:8px}
  .grid{grid-template-columns:repeat(2,1fr); gap:32px 14px}
  .p-tile{border-radius:16px}
  .gallery-controls{gap:12px}
  .gallery-nav .btn{width:44px; height:44px}
  .gallery-dots{min-height:44px}
  .p-foot{flex-direction:column; align-items:flex-start; gap:10px}
  .sheet{padding:26px 20px; border-radius:24px}
  .markdown-body .page-title{font-size:1.875rem}
  .c-row{grid-template-columns:56px minmax(0,1fr) auto; gap:12px}
  .c-thumb{width:56px; height:56px}
  .c-info{grid-column:2 / -1; min-width:0}
  .c-qty{grid-column:2; grid-row:2; gap:4px}
  .c-qty .btn{width:44px; height:44px}
  .c-line{grid-column:3; grid-row:2; text-align:right}
  .stars-row{flex-wrap:wrap}
  .star-picker .btn{min-width:44px; min-height:44px; padding:0!important}
  .stars-text{flex-basis:100%}
  .order-row{grid-template-columns:1fr auto}
  .product-bar{position:sticky; top:0; z-index:20; background:var(--bg); padding:10px 0}
}
@media (max-width: 380px){
  .grid{grid-template-columns:1fr; gap:28px}
}
@media (prefers-reduced-motion: reduce){
  *{animation:none!important; transition:none!important}
  .confirm-mark path{stroke-dashoffset:0}
}
"""

for placeholder, paths in ICONS.items():
    CSS = CSS.replace(placeholder, icon_url(paths))
