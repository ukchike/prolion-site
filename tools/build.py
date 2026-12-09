"""Generates every HTML page from shared templates. Run from the repo root: python3 tools/build.py"""
import json, os, re
from html import escape

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

EMAIL = "prolionltd@gmail.com"
WA_URL = "https://wa.me/2348060680927"
EXT = 'target="_blank" rel="noopener noreferrer"'

def ico(name, cls=""):
    p = ICONS[name]
    fill = name in ("linkedin", "x", "whatsapp")
    attrs = 'fill="currentColor"' if fill else 'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
    return f'<svg viewBox="0 0 24 24" {attrs} aria-hidden="true"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{p}</svg>'

ICONS = {
 "linkedin": '<path d="M19 3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14zM8.34 9.5H5.67v9h2.67v-9zM7 5.75a1.55 1.55 0 1 0 0 3.1 1.55 1.55 0 0 0 0-3.1zM18.34 18.5v-4.9c0-2.55-1.36-3.74-3.18-3.74a2.74 2.74 0 0 0-2.48 1.36h-.04V9.5H10v9h2.67v-4.45c0-1.17.22-2.31 1.68-2.31 1.43 0 1.45 1.34 1.45 2.39v4.37h2.54z"/>',
 "x": '<path d="M17.53 3h3.07l-6.7 7.66L21.75 21h-6.17l-4.83-6.31L5.22 21H2.14l7.16-8.19L1.5 3h6.33l4.36 5.77L17.53 3zm-1.08 16.17h1.7L7.63 4.74H5.8l10.65 14.43z"/>',
 "whatsapp": '<path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2 22l5.25-1.38a9.9 9.9 0 0 0 4.79 1.22c5.46 0 9.91-4.45 9.91-9.91A9.85 9.85 0 0 0 12.04 2zm0 1.67a8.25 8.25 0 0 1 8.25 8.24c0 4.54-3.7 8.24-8.25 8.24a8.23 8.23 0 0 1-4.2-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.2 8.2 0 0 1-1.26-4.38c0-4.54 3.7-8.24 8.25-8.24zM8.98 7.07c-.14 0-.38.05-.58.27-.2.22-.76.75-.76 1.82s.78 2.11.89 2.25c.11.14 1.54 2.35 3.73 3.3 1.82.79 2.2.63 2.62.59.42-.06 1.28-.52 1.46-1.03.18-.5.18-.94.13-1.03-.05-.09-.2-.14-.42-.25-.22-.11-1.28-.63-1.48-.7-.2-.07-.34-.11-.49.11-.14.22-.56.7-.69.85-.13.14-.25.16-.47.05-.22-.11-.92-.34-1.76-1.08-.65-.58-1.09-1.3-1.22-1.52-.13-.22-.01-.34.1-.45.1-.1.22-.25.33-.38.11-.13.14-.22.22-.36.07-.14.04-.27-.02-.38-.05-.11-.49-1.18-.67-1.61-.18-.43-.36-.37-.49-.38h-.42z"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "book": '<path d="M4 4.5A2.5 2.5 0 0 1 6.5 2H20v17H6.5A2.5 2.5 0 0 0 4 21.5v-17z"/><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M8 7h8M8 11h6"/>',
 "receipt": '<path d="M5 2h14v20l-3-2-2 2-2-2-2 2-2-2-3 2V2z"/><path d="M9 7h6M9 11h6M9 15h4"/>',
 "chart": '<path d="M3 3v18h18"/><path d="m7 15 4-5 3 3 5-7"/>',
 "doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>',
 "cog": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
 "trend": '<path d="m22 7-8.5 8.5-5-5L2 17"/><path d="M16 7h6v6"/>',
 "pie": '<path d="M21.2 15.9A10 10 0 1 1 8 2.8"/><path d="M22 12A10 10 0 0 0 12 2v10z"/>',
 "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
 "brief": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2M2 13h20"/>',
 "code": '<path d="m16 18 6-6-6-6M8 6l-6 6 6 6"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "naira": '<path d="M6 20V4l12 16V4M3 10h18M3 14h18"/>',
 "calc": '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M8 6h8M8 10h.01M12 10h.01M16 10h.01M8 14h.01M12 14h.01M16 14h.01M8 18h.01M12 18h4"/>',
 "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
 "alert": '<path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><path d="M12 9v4M12 17h.01"/>',
 "upload": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4M17 8l-5-5-5 5M12 3v12"/>',
 "spark": '<path d="m12 3-1.9 5.8a2 2 0 0 1-1.3 1.3L3 12l5.8 1.9a2 2 0 0 1 1.3 1.3L12 21l1.9-5.8a2 2 0 0 1 1.3-1.3L21 12l-5.8-1.9a2 2 0 0 1-1.3-1.3z"/>',
 "chat": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
 "invoice": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M12 18v-6M9 15l3 3 3-3"/>',
 "bell": '<path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9M13.7 21a2 2 0 0 1-3.4 0"/>',
 "wallet": '<path d="M20 12V8H6a2 2 0 0 1 0-4h12v4"/><path d="M4 6v12a2 2 0 0 0 2 2h14v-4"/><path d="M18 12a2 2 0 0 0 0 4h4v-4z"/>',
 "lock": '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
 "phone": '<rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M11 18h2"/>',
 "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 4 10 15 15 0 0 1-4 10 15 15 0 0 1-4-10 15 15 0 0 1 4-10z"/>',
 "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
 "folder": '<path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"/>',
 "repeat": '<path d="m17 2 4 4-4 4"/><path d="M3 11v-1a4 4 0 0 1 4-4h14M7 22l-4-4 4-4"/><path d="M21 13v1a4 4 0 0 1-4 4H3"/>',
 "wifi": '<path d="M5 12.6a10 10 0 0 1 14 0M8.5 16.1a5 5 0 0 1 7 0M2 8.8a15 15 0 0 1 20 0M12 20h.01"/>',
 "download": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4M7 10l5 5 5-5M12 15V3"/>',
 "grid": '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
 "eye": '<path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/>',
 "zap": '<path d="M13 2 3 14h9l-1 8 10-12h-9z"/>',
}

SOCIAL = [
    ("LinkedIn", "https://www.linkedin.com/in/ukchike/", "linkedin", "LinkedIn", True),
    ("X", "https://x.com/uk_chike", "x", "X · @uk_chike", True),
    ("WhatsApp", WA_URL, "whatsapp", "WhatsApp · +234 806 068 0927", True),
    ("Email", f"mailto:{EMAIL}", "mail", EMAIL, False),
]

def soc_icons(cls):
    out = []
    for n, u, i, _, ext in SOCIAL:
        label = n + (" (opens in a new tab)" if ext else "")
        c = f' class="{cls}"' if cls else ""
        out.append(f'<a{c} href="{u}"{" " + EXT if ext else ""} aria-label="{label}">{ico(i)}</a>')
    return "".join(out)

def soc_links(tag=None):
    out = []
    for n, u, i, t, ext in SOCIAL:
        a = f'<a href="{u}"{" " + EXT if ext else ""}>{t}{" ↗" if ext else ""}</a>'
        out.append(f"<{tag}>{a}</{tag}>" if tag else a)
    return "".join(out)

MARK = ('<svg class="mk" viewBox="0 0 40 40" aria-hidden="true"><defs><linearGradient id="mkg{k}" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#C4553A"/><stop offset="1" stop-color="#D9A04A"/></linearGradient></defs>'
        '<rect width="40" height="40" rx="11" fill="{bg}"/><path d="M12 30V10h9.2c4.6 0 7.4 2.7 7.4 6.6 0 4-2.9 6.7-7.5 6.7H17v6.7z" fill="url(#mkg{k})"/>'
        '<path d="M17 18.9h3.6c1.7 0 2.6-.9 2.6-2.3s-.9-2.2-2.6-2.2H17z" fill="{bg}"/><circle cx="29" cy="29" r="3" fill="url(#mkg{k})"/></svg>')

FAVICON = ("data:image/svg+xml," + re.sub(r"\s+", " ", MARK.format(bg="#1C2A22", k="f").replace('class="mk" ', 'xmlns="http://www.w3.org/2000/svg" '))
           ).replace("#", "%23").replace('"', "'").replace("<", "%3C").replace(">", "%3E").replace(" ", "%20")

PRODUCTS = {
 "credotax": dict(name="CredoTax", g="Cx", gc="g-credo", st="live", stl="Live", url="https://credotax-7c7n.vercel.app/",
     tag="Know what you owe, before the NRS asks.",
     blurb="NTA 2025 tax compliance: see which taxes apply, what you owe and where penalties are building, before they accrue.",
     thumb="credotax-home"),
 "prixum": dict(name="Prixum", g="Px", gc="g-prixum", st="live", stl="Live", url="https://nexus-app-ivory-eta.vercel.app/",
     tag="From bank statements to financial statements.",
     blurb="Upload a bank statement; get categorised transactions, IFRS-aligned statements, invoicing and an assistant that answers from your own books.",
     thumb="prixum-dashboard"),
 "finance-flow": dict(name="Finance Flow", g="Ff", gc="g-ff", st="build", stl="Android · Coming to Google Play", url=None,
     tag="Your money, every account, one view.",
     blurb="A full personal and small-business money manager for Android: one-line quick add, budgets that pace your spending, projects, widgets and statement import.",
     thumb=None),
 "bankbalance": dict(name="BankBalance", g="Bb", gc="g-bankbal", st="build", stl="Android · Early access", url=None,
     tag="Every bank balance, on one screen.",
     blurb="Reads the alerts your banks already send and totals your balances by currency, without ever asking for a bank login, PIN or OTP.",
     thumb=None),
}
ORDER = ["credotax", "prixum", "finance-flow", "bankbalance"]

def head(title, desc, path, extra="", cls=""):
    bodycls = f' class="{cls}"' if cls else ""
    return f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{title}</title>
<meta name="description" content="{desc}" />
<link rel="canonical" href="{path}" />
<meta name="theme-color" content="#111B16" />
<meta property="og:title" content="{title}" />
<meta property="og:description" content="{desc}" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="Prolion Ltd" />
<meta property="og:image" content="/og-image.png" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{title}" />
<meta name="twitter:description" content="{desc}" />
<meta name="twitter:image" content="/og-image.png" />
<link rel="icon" href="{FAVICON}" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT@0,9..144,400..700,0..100;1,9..144,400..700,0..100&family=Instrument+Sans:ital,wght@0,400..700;1,400&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="/assets/site.css" />{extra}
<script src="/assets/site.js" defer></script>
</head>
<body{bodycls}>
<a class="skip" href="#main">Skip to content</a>
<div class="prog" aria-hidden="true"></div>
'''

def header(current=None):
    def nl(href, label, key):
        cur = ' aria-current="page"' if current == key else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    links = nl("/#services", "Services", "services") + nl("/#method", "Method", "method") + nl("/#products", "Products", "products") + nl("/#founder", "Founder", "founder")
    return f'''<header class="hdr" id="top">
  <nav class="nav wrap" id="nav" aria-label="Main">
    <a class="brand" href="/" aria-label="Prolion Ltd home">{MARK.format(bg="#1C2A22", k="h")}<span class="bt"><b>Prolion</b><small>Ltd · RC 9642532</small></span></a>
    <div class="nlinks">{links}</div>
    <div class="ncta">{soc_icons("iconl")}<a href="/#contact" class="btn btn-sig">Request a consultation</a>
      <button class="tgl" id="tgl" aria-label="Open menu" aria-expanded="false" aria-controls="mob"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
    </div>
  </nav>
  <div class="mobile" id="mob"><div class="wrap">{links}{soc_links()}<a href="/#contact" class="btn btn-sig">Request a consultation</a></div></div>
</header>
<main id="main">
'''

def footer():
    prods = "".join(f'<li><a href="/products/{s}">{PRODUCTS[s]["name"]}</a></li>' for s in ORDER)
    return f'''</main>
<footer class="ft"><div class="wrap">
  <div class="ftgrid">
    <div>
      <a class="brand" href="/" aria-label="Prolion Ltd home">{MARK.format(bg="#22332A", k="f2")}<span class="bt"><b>Prolion</b><small>Ltd · RC 9642532</small></span></a>
      <p class="ftabout">Finance, tax, data and technology for Nigerian businesses, and the software we build to run them.</p>
      <div class="ftsoc">{soc_icons("")}</div>
    </div>
    <div class="ftcol"><h4>Services</h4><ul><li><a href="/#services">Bookkeeping</a></li><li><a href="/#services">Tax returns</a></li><li><a href="/#services">Management accounts</a></li><li><a href="/#services">Financial modelling</a></li><li><a href="/#services">Data &amp; analytics</a></li></ul></div>
    <div class="ftcol"><h4>Products</h4><ul>{prods}</ul></div>
    <div class="ftcol"><h4>Company</h4><ul><li><a href="/#founder">Founder</a></li><li><a href="/#method">Method</a></li><li><a href="/#contact">Contact</a></li></ul></div>
    <div class="ftcol"><h4>Connect</h4><ul>{soc_links("li")}</ul></div>
  </div>
  <div class="ftbot"><span>© <span id="yr">2026</span> Prolion Ltd · RC 9642532 · Lagos, Nigeria</span><span>Numbers, compliance, software.</span></div>
</div></footer>
</body>
</html>
'''

def stat(s, dark=False):
    p = PRODUCTS[s]
    return f'<span class="stat {p["st"]}">{p["stl"]}</span>'

def bb_screen(anim=True):
    return f'''<div class="bb{" anim" if anim else ""}">
  <div class="bb-h"><b>Balances</b><span>Updated 09:42</span></div>
  <div class="bb-tot"><small>Total · NGN</small><b>₦4,862,310.55</b><span>Across 4 naira accounts</span></div>
  <div class="bb-cur"><div><small>USD</small><b>$2,140.00</b></div><div><small>GBP</small><b>£380.25</b></div></div>
  <div class="bb-l">Accounts</div>
  <div class="bb-acc"><i style="background:#3F6274">B1</i><div><b>Bank one · Current</b><small>••4821 · from alert</small></div><em>₦2,915,400.00</em></div>
  <div class="bb-acc"><i style="background:#C4553A">B2</i><div><b>Bank two · Savings</b><small>••0937 · from alert</small></div><em>₦1,402,910.55</em></div>
  <div class="bb-acc"><i style="background:#4F7D57">B2</i><div><b>Bank two · Domiciliary</b><small>••5530 · USD</small></div><em>$2,140.00</em></div>
  <div class="bb-acc"><i style="background:#22332A">B3</i><div><b>Bank three · Current</b><small>••7714 · from alert</small></div><em>₦544,000.00</em></div>
  <div class="bb-alert"><i>⚡</i><span>New alert read: Bank one ••4821, balance updated.</span></div>
</div>'''

def product_card(s, d=0):
    p = PRODUCTS[s]
    if s == "finance-flow":
        shot = '<div class="shot phones"><img src="/assets/shots/ff-dashboard-dark.webp" alt="" loading="lazy" width="600" height="1298"><img src="/assets/shots/ff-budgets-dark.webp" alt="" loading="lazy" width="600" height="1298"></div>'
    elif s == "bankbalance":
        shot = '<div class="shot phones"><img src="/assets/shots/bb-dashboard.webp" alt="" loading="lazy" width="450" height="1000"><img src="/assets/shots/bb-dashboard-dark.webp" alt="" loading="lazy" width="450" height="1000"></div>'
    else:
        shot = f'<div class="shot"><img src="/assets/shots/{p["thumb"]}.webp" alt="" loading="lazy" width="1600" height="1000"></div>'
    ext = f'<a class="ext" href="{p["url"]}" {EXT}>Open the live app ↗</a>' if p["url"] else ""
    return f'''<article class="pc rv" style="--d:{d}s" data-tilt>
  {shot}
  <div class="body">
    <div class="top"><span class="g {p["gc"]}">{p["g"]}</span><h3>{p["name"]}</h3>{stat(s)}</div>
    <p class="tag">{p["tag"]}</p>
    <p>{p["blurb"]}</p>
    <div class="go"><a class="more" href="/products/{s}">Explore {p["name"]} <span class="arr">→</span></a>{ext}</div>
  </div>
</article>'''

def other_products(cur):
    out = []
    for s in ORDER:
        if s == cur: continue
        p = PRODUCTS[s]
        out.append(f'<div class="oc rv"><span class="g {p["gc"]}">{p["g"]}</span><div><a href="/products/{s}"><b>{p["name"]}</b></a><span class="t">{p["tag"]}</span></div><span class="arr">→</span></div>')
    return "".join(out)

def frame(src, url, alt, w=1600, h=1000, eager=False):
    return f'<div class="frame"><div class="bar"><i></i><i></i><i></i><span>{url}</span></div><img src="/assets/shots/{src}.webp" alt="{escape(alt)}" width="{w}" height="{h}"{"" if eager else " loading=" + chr(34) + "lazy" + chr(34)}></div>'

def gallery(items, caption, dark=False):
    tabs = "".join(f'<button class="gal-tab" role="tab" aria-selected="{"true" if i == 0 else "false"}" aria-controls="gs{i}"><b>{t}</b><span>{d}</span></button>' for i, (t, d, _) in enumerate(items))
    slides = "".join(f'<div id="gs{i}" role="tabpanel" class="{"on" if i == 0 else ""}">{v}</div>' for i, (_, _, v) in enumerate(items))
    return f'''<div class="gal" data-gal>
  <div class="gal-tabs" role="tablist" aria-label="Screens">{tabs}</div>
  <div class="gal-view rv-s"><div class="gal-stack">{slides}</div><p class="cap">{caption}</p></div>
</div>'''

def steps(items):
    out = "".join(f'<div class="step rv" style="--d:{i*.08}s"><span class="k">0{i+1}</span><span class="t">{a}</span><h3>{h}</h3><p>{p}</p></div>' for i, (a, h, p) in enumerate(items))
    return f'<div class="steps"><span class="bar" aria-hidden="true"></span>{out}</div>'

def feats(items):
    return '<div class="feats">' + "".join(f'<div class="ft-c rv" style="--d:{(i%3)*.08}s"><span class="ic">{ico(ic)}</span><h3>{h}</h3><p>{p}</p></div>' for i, (ic, h, p) in enumerate(items)) + "</div>"

def fit(items):
    return "<ul>" + "".join(f'<li class="rv" style="--d:{i*.06}s">{x}</li>' for i, x in enumerate(items)) + "</ul>"

def specs(items):
    return '<div class="wrap specs-wrap"><div class="specs rv">' + "".join(f"<div><span>{k}</span><b>{v}</b></div>" for k, v in items) + "</div></div>"

def p_hero(s, h1, lead, actions, visual):
    p = PRODUCTS[s]
    return f'''<section class="hero p-hero dark"><div class="grid-bg"></div><div class="glow"></div><div class="glow b"></div>
  <div class="wrap hgrid">
    <div class="hero-in">
      <nav class="crumb" aria-label="Breadcrumb"><a href="/">Prolion</a><span>/</span><a href="/#products">Products</a><span>/</span><span aria-current="page">{p["name"]}</span></nav>
      <div class="p-id"><span class="g {p["gc"]}">{p["g"]}</span>{stat(s)}</div>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
      <div class="hact">{actions}</div>
    </div>
    <div class="hero-in">{visual}</div>
  </div>
</section>'''

def cta(h, actions):
    return f'''<section class="sec dark cta"><div class="glow"></div><div class="wrap cta-band">
  <div><span class="eb">Talk to us</span><h2>{h}</h2></div>
  <div class="hact">{actions}</div>
</div></section>'''

def tail_sections(s, fit_title, fit_lead, fit_items, note=""):
    p = PRODUCTS[s]
    n = f'<p class="note">{note}</p>' if note else ""
    return f'''<section class="sec white"><div class="wrap fit">
  <div class="shead"><span class="eb">Who it's for</span><h2>{fit_title}</h2><p class="lead">{fit_lead}</p>{n}</div>
  {fit(fit_items)}
</div></section>
<section class="sec"><div class="wrap">
  <div class="shead"><span class="eb">More from Prolion</span><h2>Other products.</h2></div>
  <div class="others">{other_products(s)}</div>
</div></section>'''

def write(path, html):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w") as f: f.write(html)

# ═════════════ HOME ═════════════
SERVICES = [
 ("book", "Bookkeeping", "Clean, current records kept month to month, so you always know where the money is and audit season holds no surprises."),
 ("receipt", "Tax returns &amp; compliance", "CIT, VAT, WHT and PAYE prepared, computed and filed correctly with the NRS. Deadlines met; penalties avoided."),
 ("chart", "Management accounts", "Monthly P&amp;L, balance sheet and cash flow that show how the business is really performing."),
 ("doc", "Financial statements", "IFRS-aligned year-end accounts and notes, fit to put before a bank, an investor or a regulator."),
 ("cog", "Accounting software set-up", "Implementation, migration and training on QuickBooks, Sage, Zoho or Odoo: your books on a real system."),
 ("trend", "Financial modelling", "Forecasts, budgets, valuations and scenario models that stand up to scrutiny, for decisions and funding rounds."),
 ("pie", "Data &amp; business analytics", "Dashboards and analysis that turn raw transactions into the few numbers that drive your decisions."),
 ("shield", "Audit &amp; tax authority support", "Pre-audit workbooks, objection letters and reconciliations built to withstand an NRS review."),
 ("brief", "Advisory &amp; retainers", "A fractional finance and advisory function: strategy and operations support without a full-time hire."),
 ("code", "Software &amp; automation", "Custom finance tools, workflow automation and data systems, from one dashboard to a full product."),
]

def home():
    svc = "".join(f'<div class="svc-c rv" style="--d:{(i%3)*.07}s"><span class="n">{(i+1):02d}</span><span class="ic">{ico(ic)}</span><h3>{h}</h3><p>{p}</p></div>' for i, (ic, h, p) in enumerate(SERVICES))
    ticker = "".join(f"<li>{x}</li>" for x in ["CIT returns", "VAT filings", "WHT remittance", "PAYE", "NTA 2025 compliance", "IFRS reporting", "Management accounts", "NRS desk reviews", "Year-end statements", "Financial models"])
    sectors = "".join(f'<span class="chip">{x}</span>' for x in ["SMEs", "Construction", "Manufacturing", "Energy", "Services", "Technology &amp; startups", "The informal sector"])
    prods = "".join(product_card(s, (i % 2) * .1) for i, s in enumerate(ORDER))
    opts = "".join(f"<option>{h}</option>" for _, h, _ in SERVICES) + "<option>One of your products</option><option>Something else</option>"
    html = head("Prolion Ltd — Finance, Tax, Data &amp; Technology · Lagos",
                "Prolion Ltd is a Lagos firm for finance, tax, data and technology: bookkeeping, tax returns, financial statements, modelling, analytics and advisory, plus the software we build: CredoTax, Prixum, Finance Flow and BankBalance. RC 9642532.", "/")
    html += header()
    html += f'''<section class="hero dark"><div class="grid-bg"></div><div class="glow"></div><div class="glow b"></div>
  <div class="wrap hgrid">
    <div class="hero-in">
      <span class="eb">Lagos, Nigeria · RC 9642532</span>
      <h1>We run the numbers behind <span class="rot"><span class="on">your books.</span><span>your taxes.</span><span>your data.</span><span>your software.</span></span></h1>
      <p class="lead">Bookkeeping, tax compliance, reporting and modelling for Nigerian businesses, and the software that keeps it all running, including four products of our own.</p>
      <div class="hact"><a href="#contact" class="btn btn-sig">Request a consultation <span class="arr">→</span></a><a href="#products" class="btn btn-ghost">See our products</a></div>
      <div class="hstats"><div><b data-count="10" data-suf="+">10+</b><span>Years in practice</span></div><div><b data-count="10">10</b><span>Service lines</span></div><div><b data-count="4">4</b><span>Products built</span></div></div>
    </div>
    <div class="hero-in"><div style="position:relative">
      <div class="dash" aria-hidden="true">
        <div class="dash-h"><span>Client dashboard · sample</span><span class="live">Reconciled</span></div>
        <div class="kpis"><div class="kpi"><span>Revenue · YTD</span><b>₦48.2m</b><i>▲ 12.4%</i></div><div class="kpi"><span>Net margin</span><b>18.6%</b><i>▲ 2.1 pts</i></div><div class="kpi"><span>Tax provision</span><b>₦3.1m</b><i>On schedule</i></div></div>
        <div class="chart"><svg viewBox="0 0 400 150" preserveAspectRatio="none">
          <defs><linearGradient id="lg" x1="0" x2="1"><stop offset="0" stop-color="#C4553A"/><stop offset="1" stop-color="#D9A04A"/></linearGradient>
          <linearGradient id="ag" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C4553A" stop-opacity=".35"/><stop offset="1" stop-color="#C4553A" stop-opacity="0"/></linearGradient></defs>
          <path class="gl" d="M0 30H400M0 70H400M0 110H400"/>
          <path class="ar" d="M0 120 C40 112 60 118 90 100 S150 92 180 80 S240 86 270 62 S340 40 400 22 V150 H0Z"/>
          <path class="ln2" d="M0 128 C50 124 90 120 140 114 S230 104 280 96 S360 86 400 80"/>
          <path class="ln" d="M0 120 C40 112 60 118 90 100 S150 92 180 80 S240 86 270 62 S340 40 400 22"/>
          <circle class="dot" cx="400" cy="22" r="6"/>
        </svg><div class="ch-legend"><span><i></i>Cash position</span><span><i class="b"></i>Last year</span></div></div>
      </div>
      <div class="ob o1"><span class="ic">{ico("check")}</span><div>VAT return filed<small>Before the 21st</small></div></div>
      <div class="ob o2"><span class="ic">{ico("trend")}</span><div>Board pack ready<small>Month-end closed</small></div></div>
    </div></div>
  </div>
</section>
<div class="ticker" aria-hidden="true"><div class="track"><ul>{ticker}</ul><ul>{ticker}</ul></div></div>

<section class="sec" id="services"><div class="wrap">
  <div class="shead"><span class="eb">Services</span><h2>Ten services. One practice you can hold to account.</h2><p class="lead">Take one, or all of them: from the books, to the data behind them, to the software that runs the business.</p></div>
  <div class="svc">{svc}</div>
</div></section>

<div class="sectors"><div class="wrap"><span class="lbl">We work with</span>{sectors}</div></div>

<section class="sec dark" id="method"><div class="grid-bg"></div><div class="wrap" style="position:relative">
  <div class="shead"><span class="eb">The method</span><h2>Every engagement, in the same order.</h2><p class="lead">A deliberate sequence, whether the job is a single filing or a multi-entity group.</p></div>
  {steps([("Diagnose","Understand the position","We review your records, filings and systems to establish exactly where the business stands."),("Structure","Put the books in order","Clean bookkeeping and IFRS-aligned statements, running on a proper accounting system."),("Report &amp; file","Meet every obligation","Management accounts, returns and reporting delivered accurately and on time, every period."),("Advise","Plan what's next","Modelling, analytics and ongoing counsel turn your numbers into forward decisions.")])}
</div></section>

<section class="sec alt" id="products"><div class="wrap">
  <div class="shead"><span class="eb">Products</span><h2>Four products, built in-house.</h2><p class="lead">When the tools we needed didn't exist for the Nigerian market, we built them. Each one comes from problems we meet in client work.</p></div>
  <div class="prods">{prods}</div>
</div></section>

<section class="sec white" id="founder"><div class="wrap f-grid">
  <div class="f-card rv-s"><div class="glow"></div>
    <p class="qt">“Good businesses shouldn't lose sleep over their books or the taxman. My job is to be the steady, reliable hand on your numbers, all year round.”</p>
    <div class="f-by"><span class="av">K</span><div><b>Kingsley Uzoka</b><span>Founder · Tax &amp; Finance Practitioner</span></div></div>
    <div class="creds"><span>FMVA®</span><span>BIDA®</span><span>10+ years in practice</span></div>
  </div>
  <div>
    <div class="shead" style="margin-bottom:1.6rem"><span class="eb">The founder</span><h2>Accountant first. Builder second.</h2></div>
    <ul class="pts">
      <li class="rv"><span class="ic">{ico("check")}</span><div><b>10+ years across the lifecycle</b><p>From first ledger to full consolidation, single filings to multi-entity groups, across construction, energy and more.</p></div></li>
      <li class="rv" style="--d:.08s"><span class="ic">{ico("chart")}</span><div><b>Certified in modelling &amp; analytics</b><p>FMVA® (financial modelling &amp; valuation) and BIDA® (business intelligence &amp; data analytics).</p></div></li>
      <li class="rv" style="--d:.16s"><span class="ic">{ico("naira")}</span><div><b>Built for the Nigerian reality</b><p>NTA 2025, the NRS, SME cash flow and the informal sector, designed around how business actually works here.</p></div></li>
    </ul>
  </div>
</div></section>

<section class="sec dark contact" id="contact"><div class="glow b"></div><div class="wrap c-grid">
  <div>
    <span class="eb">Open an engagement</span>
    <h2 style="margin:.9rem 0 1rem;max-width:16ch">Let's get your numbers in order.</h2>
    <p class="lead">Tell us about your business and what you need. We usually reply within one business day with what needs doing and what it costs.</p>
    <div class="chans">
      <a href="mailto:{EMAIL}">{ico("mail")}{EMAIL}</a>
      <a href="{WA_URL}" {EXT}>{ico("whatsapp")}WhatsApp · +234 806 068 0927 ↗</a>
      <a href="https://www.linkedin.com/in/ukchike/" {EXT}>{ico("linkedin")}LinkedIn ↗</a>
      <a href="https://x.com/uk_chike" {EXT}>{ico("x")}X · @uk_chike ↗</a>
      <span class="loc">Lagos, Nigeria · RC 9642532</span>
    </div>
    <div class="next"><span class="eb">What happens next</span><ol><li><b>We review your enquiry.</b></li><li><b>We reply within one business day</b> with next steps and an indicative cost.</li><li><b>A short call or WhatsApp chat</b> to agree scope. No obligation.</li></ol></div>
  </div>
  <div class="form-card rv-s">
    <div id="formWrap">
      <div class="fc-h">Request a consultation</div>
      <p class="fc-sub">Fields marked <span style="color:var(--signal-ink)">*</span> are required.</p>
      <form class="frm" id="leadForm" action="https://formspree.io/f/xwvdokey" method="POST" novalidate>
        <div class="fld"><label for="name">Name <span class="req">*</span></label><input type="text" id="name" name="name" autocomplete="name" required /></div>
        <div class="fld"><label for="email">Email <span class="req">*</span></label><input type="email" id="email" name="email" autocomplete="email" required /></div>
        <div class="fld"><label for="phone">Phone / WhatsApp</label><input type="tel" id="phone" name="phone" autocomplete="tel" /></div>
        <div class="fld"><label for="company">Business name</label><input type="text" id="company" name="company" autocomplete="organization" /></div>
        <div class="fld full"><label for="service">What do you need help with?</label><select id="service" name="service"><option value="" selected>Select a service…</option>{opts}</select></div>
        <div class="fld full"><label for="message">Message <span class="req">*</span></label><textarea id="message" name="message" placeholder="A sentence or two about your business and what you'd like help with." required></textarea></div>
        <input type="text" name="_gotcha" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true" />
        <input type="hidden" name="_subject" value="New consultation request — Prolion website" />
        <div class="form-status" id="formStatus" role="alert"></div>
        <button type="submit" class="btn btn-ink" id="formSubmit">Send request <span class="arr">→</span></button>
        <p class="form-note">By sending this, you agree to be contacted about your enquiry.</p>
      </form>
    </div>
    <div class="form-success" id="formSuccess" role="status">
      <div class="tick"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg></div>
      <h3>Thank you, your request is in.</h3>
      <p>We'll be in touch within one business day. For anything urgent, message us on WhatsApp.</p>
    </div>
  </div>
</div></section>
'''
    html += footer()
    write("index.html", html)

# ═════════════ CREDOTAX ═════════════
def credotax():
    p = PRODUCTS["credotax"]; s = "credotax"
    html = head("CredoTax — NTA 2025 tax compliance · Prolion Ltd",
                "CredoTax shows Nigerian businesses which taxes apply under the Nigeria Tax Act 2025, what they owe, and where penalty exposure is building. Free compliance profile, free PAYE calculator and tax guide.", "/products/credotax", cls="theme-credotax")
    html += header("products")
    html += p_hero(s, "Know what you owe, <span class=\"grad-t\" style=\"background:linear-gradient(120deg,#E7C468,#B98F2E);-webkit-background-clip:text;background-clip:text;color:transparent\">before the NRS asks.</span>",
        "Under the Nigeria Tax Act 2025 many small companies now pay far less than they fear, and many don't know it yet. CredoTax shows exactly which taxes apply to you, what you owe, and where penalties are quietly building.",
        f'<a href="{p["url"]}" class="btn btn-sig" {EXT}>Get a free compliance profile <span class="arr">↗</span></a><a href="#screens" class="btn btn-ghost">See it in action</a>',
        f'<div class="tilt">{frame("credotax-home", "credotax-7c7n.vercel.app", "CredoTax home page with a sample penalty exposure summary", eager=True)}</div>')
    html += specs([("Platform", "Web app"), ("Covers", "NTA 2025"), ("Profile", "15 questions"), ("To start", "Free · no card")])
    html += f'''<section class="sec" id="screens"><div class="wrap">
  <div class="shead"><span class="eb">Inside CredoTax</span><h2>Three tools, one compliance picture.</h2><p class="lead">Everything below is the live product. The PAYE calculator and tax guide are free to use with no sign-up.</p></div>
  {gallery([
    ("Penalty exposure at a glance", "Each obligation is flagged as overdue, upcoming or missing a process, with an estimated naira exposure.", frame("credotax-home", "credotax-7c7n.vercel.app", "CredoTax penalty exposure summary")),
    ("Free PAYE calculator", "Enter a salary by component and see monthly and annual PAYE and take-home pay under NTA 2025.", frame("credotax-paye", "credotax-7c7n.vercel.app · PAYE calculator", "CredoTax PAYE calculator showing estimated PAYE and take-home pay")),
    ("Every Nigerian tax, explained", "A reference to each tax under the Act: the section, the rate, when returns fall due and what being late costs.", frame("credotax-guide", "credotax-7c7n.vercel.app · Tax guide", "CredoTax guide to Nigerian taxes under NTA 2025")),
  ], "Live product screenshots · credotax-7c7n.vercel.app")}
</div></section>
<section class="sec alt"><div class="wrap">
  <div class="shead"><span class="eb">What it does</span><h2>Compliance you can see coming.</h2></div>
  {feats([
    ("target", "What applies to you", "A short questionnaire maps your business to the taxes and obligations that actually apply, not a generic checklist."),
    ("calc", "Liabilities, calculated", "Compute what each tax is likely to cost under the NTA 2025 rules, so the number is known before the return is due."),
    ("calendar", "Every deadline tracked", "Filing and remittance dates for each obligation in one place, so nothing slips between periods."),
    ("alert", "Penalty exposure, early", "Overdue periods and missing processes are flagged with an estimated naira exposure while they can still be fixed."),
    ("doc", "Tax Clearance readiness", "See what a Tax Clearance Certificate unlocks (contracts, loans, visas) and what stands between you and one."),
    ("lock", "Private by design", "Your information is never shared with the NRS or anyone else. CredoTax is guidance, not a filing with the authority."),
  ])}
</div></section>
<section class="sec dark"><div class="grid-bg"></div><div class="wrap" style="position:relative">
  <div class="shead"><span class="eb">How it works</span><h2>From uncertainty to a plan in minutes.</h2></div>
  {steps([("Answer","Tell us about the business","Fifteen questions about your company, staff, sales and contracts."),("Map","See what applies","CredoTax maps you to the taxes and obligations under NTA 2025."),("Measure","Quantify exposure","Liabilities and penalty exposure are estimated for each obligation."),("Act","Fix it in order","Deal with the most expensive exposure first, before it grows.")])}
</div></section>
'''
    html += tail_sections(s, "Built for businesses facing NTA 2025.",
        "CredoTax is built by Prolion Ltd, a Lagos finance and tax practice, from the questions clients ask us every week.",
        ["SMEs that file their own CIT, VAT, WHT and PAYE", "Founders who want to know their tax position before the NRS does", "Accountants and advisers managing several clients", "Finance teams adapting to the Nigeria Tax Act 2025", "Businesses that need a Tax Clearance Certificate for a contract or loan"],
        "CredoTax is a compliance guidance tool. It is not an official tax assessment and does not replace advice from a qualified tax practitioner.")
    html += cta("Want a practitioner to act on what CredoTax finds?",
        f'<a href="{p["url"]}" class="btn btn-sig" {EXT}>Open CredoTax <span class="arr">↗</span></a><a href="/#contact" class="btn btn-ghost">Request a consultation</a>')
    html += footer()
    write("products/credotax.html", html)

# ═════════════ PRIXUM ═════════════
def prixum():
    p = PRODUCTS["prixum"]; s = "prixum"
    html = head("Prixum — bank statements to financial statements · Prolion Ltd",
                "Prixum reads Nigerian bank statements and builds IFRS-aligned financial statements: P&L, balance sheet, cash flow and trial balance, plus invoicing, budgets, tax workbooks and an assistant that answers from your own books.", "/products/prixum", cls="theme-prixum")
    html += header("products")
    html += p_hero(s, "Turn bank statements into <span style=\"background:linear-gradient(120deg,#3FD9BE,#0E6B5C);-webkit-background-clip:text;background-clip:text;color:transparent\">real financial statements.</span>",
        "Prixum reads your bank statements and builds IFRS-aligned financial statements you can take to the bank, to investors or to your auditor. Built by accountants, powered by AI. Formerly NEXUS.",
        f'<a href="{p["url"]}" class="btn btn-sig" {EXT}>Get started free <span class="arr">↗</span></a><a href="#screens" class="btn btn-ghost">See the product</a>',
        f'<div class="tilt">{frame("prixum-dashboard", "nexus-app-ivory-eta.vercel.app", "The Prixum dashboard with cash, income, expense and net profit", 1560, 1000, eager=True)}</div>')
    html += specs([("Platform", "Web app"), ("Reads", "PDF · CSV · Excel"), ("Produces", "IFRS statements"), ("To start", "Free plan")])
    html += f'''<section class="sec" id="screens"><div class="wrap">
  <div class="shead"><span class="eb">Inside Prixum</span><h2>One system, from the bank line to the board pack.</h2><p class="lead">Screens from the live product.</p></div>
  {gallery([
    ("Dashboard", "A plain-English read of the month above cash, income, expenses and net profit.", frame("prixum-dashboard", "Prixum · Dashboard", "Prixum dashboard", 1560, 1000)),
    ("Live financial statements", "P&amp;L, balance sheet, cash flow and trial balance, always current, with every total traceable to the bank line behind it.", frame("prixum-reports", "Prixum · Reports", "Prixum reports screen showing a profit and loss statement", 1560, 1000)),
    ("Sales &amp; invoicing", "Quotes and invoices with payment status; revenue books itself when a payment lands.", frame("prixum-sales", "Prixum · Sales", "Prixum sales screen listing invoices and their status", 1560, 1000)),
    ("Budgets", "Budget against actual, line by line, so overspending shows up while you can still act.", frame("prixum-budget", "Prixum · Budget", "Prixum budget versus actual screen", 1560, 1000)),
  ], "Live product screenshots · nexus-app-ivory-eta.vercel.app")}
</div></section>
<section class="sec alt"><div class="wrap">
  <div class="shead"><span class="eb">What it does</span><h2>The bookkeeping, done from the statement you already have.</h2></div>
  {feats([
    ("upload", "Reads your statements", "PDF, CSV or Excel statements from major Nigerian banks. No manual re-keying."),
    ("spark", "AI categorisation", "Sales, expenses, loans and transfers sorted automatically, with categories built around Nigerian accounting practice."),
    ("eye", "You stay in control", "Review and correct anything before it's final. Nothing is finalised without your review."),
    ("doc", "IFRS-aligned statements", "Profit &amp; loss, balance sheet, cash flow and trial balance, ready for a bank, investor or auditor."),
    ("invoice", "Invoicing built in", "Quotes, invoices, recurring bills and customer statements, with payment status tracked in one place."),
    ("chat", "Ask your own books", "An assistant answers questions like “who owes me money?” strictly from your transactions, with every answer traceable."),
  ])}
</div></section>
<section class="sec dark"><div class="grid-bg"></div><div class="wrap" style="position:relative">
  <div class="shead"><span class="eb">How it works</span><h2>From raw statement to finished accounts in four steps.</h2></div>
  {steps([("Upload","Add a bank statement","PDF, CSV or Excel, from any major Nigerian bank."),("Categorise","AI sorts the ledger","Every transaction categorised against a Nigerian chart of accounts."),("Review","Correct in seconds","Check the AI's work and adjust anything before it's final."),("Report","Get your statements","IFRS-aligned statements, tax workbooks and reports, ready to share.")])}
</div></section>
<section class="sec white"><div class="wrap">
  <div class="shead"><span class="eb">Tax &amp; statutory filing</span><h2>The returns, filled in from the books they came from.</h2><p class="lead">Prixum prepares the working files from the same numbers it shows you; you review and sign. It does not replace your accountant's judgement.</p></div>
  {feats([("receipt","VAT return workbook","Sales and purchases schedules filled in from your own books, with gaps flagged before you file."),("brief","PAYE schedules","Employee schedules and monthly remittance computed from payroll, ready for the state revenue service."),("repeat","WHT both ways","Withholding tax you deducted from suppliers and tax customers withheld from you, tracked on both sides.")])}
</div></section>
'''
    html += tail_sections(s, "For businesses whose records live in the bank.",
        "Prixum is built by Prolion Ltd, an accounting practice, for the way Nigerian small businesses actually keep records.",
        ["Small businesses without a full-time bookkeeper", "Founders who need statements for a bank, investor or grant", "Accountants who want a faster first draft from client statements", "Businesses preparing VAT, PAYE and WHT schedules", "Anyone whose records live mainly in bank statements"])
    html += cta("Need your statements prepared, or reviewed by a practitioner?",
        f'<a href="{p["url"]}" class="btn btn-sig" {EXT}>Open Prixum <span class="arr">↗</span></a><a href="/#contact" class="btn btn-ghost">Request a consultation</a>')
    html += footer()
    write("products/prixum.html", html)

# ═════════════ BANKBALANCE ═════════════
def bankbalance():
    s = "bankbalance"
    html = head("BankBalance — every bank balance on one screen · Prolion Ltd",
                "BankBalance is an Android app in development that reads your bank alerts and totals balances by currency across every account you hold. No bank logins, PINs or OTPs collected; local-first storage.", "/products/bankbalance", cls="theme-bankbalance")
    html += header("products")
    html += p_hero(s, "Every bank balance, <span style=\"background:linear-gradient(120deg,#6FA0F2,#1C4FB0);-webkit-background-clip:text;background-clip:text;color:transparent\">on one screen.</span>",
        "BankBalance reads the alerts your banks already send and keeps a running balance for every account, totalled by currency, without ever asking for a bank login, PIN or OTP.",
        '<a href="https://github.com/ukchike/Bankbalance/releases/latest/download/bankbalance-release.apk" class="btn btn-sig" rel="noopener">Download early build (APK) <span class="arr">↓</span></a><a href="#how" class="btn btn-ghost">How it works</a><p class="dl-note">Android 8+ early-access build, about 11 MB · In development, so expect changes · <a href="/#contact">Get notified at launch</a></p>',
        f'<div style="text-align:center"><div class="phone solo"><div class="scr" data-cycle="3400"><img class="on" src="/assets/shots/bb-dashboard.webp" alt="BankBalance dashboard screen" width="450" height="1000"><img src="/assets/shots/bb-accounts.webp" alt="BankBalance accounts screen" width="450" height="1000"><img src="/assets/shots/bb-transactions.webp" alt="BankBalance transactions screen" width="450" height="1000"><img src="/assets/shots/bb-dashboard-dark.webp" alt="BankBalance dark-mode dashboard screen" width="450" height="1000"></div></div><span class="preview-tag">Development build · sample data · screens may change</span></div>')
    html += specs([("Platform", "Android"), ("Status", "Early access"), ("Currencies", "NGN, USD &amp; more"), ("Storage", "Local-first")])
    html += f'''<section class="sec"><div class="wrap">
  <div class="shead"><span class="eb">What it does</span><h2>Your true position, without handing over your logins.</h2></div>
  {feats([
    ("wallet", "All accounts together", "Several accounts at the same bank, several banks, naira and foreign currency, each tracked on its own."),
    ("naira", "Totals by currency", "Balances are summed per currency with exact decimal arithmetic. Naira is never mixed with dollars."),
    ("bell", "Reads your alerts", "With your permission, it reads bank notifications and SMS alerts on your phone and extracts the reported balance."),
    ("lock", "No credentials, ever", "No bank logins, PINs or OTPs are collected. It only reads alerts your bank already sends you."),
    ("eye", "You choose what counts", "Exclude an account from totals or hide it from the dashboard, independently."),
    ("download", "Categories, budgets &amp; export", "Transactions are suggested a category, can feed monthly budgets, and export to CSV."),
  ])}
</div></section>
<section class="sec"><div class="wrap">
  <div class="shead"><span class="eb">The app</span><h2>Inside the current build.</h2><p class="lead">Screens rendered from the app's development code with sample accounts. Layout and wording may change before launch.</p></div>
  {gallery([
    ("Dashboard", "Totals per currency, with each included account and its latest reported balance.", '<div class="phone solo" style="animation:none"><div class="scr"><img class="on" src="/assets/shots/bb-dashboard.webp" alt="BankBalance dashboard" loading="lazy" width="450" height="1000"></div></div>'),
    ("Accounts", "Every account with its bank, currency and whether it counts towards totals.", '<div class="phone solo" style="animation:none"><div class="scr"><img class="on" src="/assets/shots/bb-accounts.webp" alt="BankBalance accounts list" loading="lazy" width="450" height="1000"></div></div>'),
    ("Transactions", "Debits and credits picked up from alerts, with suggested categories.", '<div class="phone solo" style="animation:none"><div class="scr"><img class="on" src="/assets/shots/bb-transactions.webp" alt="BankBalance transactions" loading="lazy" width="450" height="1000"></div></div>'),
    ("Dark mode", "The same dashboard in the dark theme.", '<div class="phone solo" style="animation:none"><div class="scr"><img class="on" src="/assets/shots/bb-dashboard-dark.webp" alt="BankBalance dashboard in dark mode" loading="lazy" width="450" height="1000"></div></div>'),
  ], "Development build with sample data, not live balances.")}
</div></section>
<section class="sec dark" id="how"><div class="grid-bg"></div><div class="wrap" style="position:relative">
  <div class="shead"><span class="eb">How it works</span><h2>From bank alert to balance.</h2><p class="lead">Balances are the latest reported figures from your alerts, not a live bank connection, and each one keeps its source and timestamp.</p></div>
  {steps([("Add","Add your accounts","Bank, account type, currency and the last four digits."),("Allow","Opt in to alerts","Grant notification access. Nothing is read until you do."),("Match","Balances update","Each alert is parsed and matched carefully to the right account."),("Review","See one total","Unclear matches wait in a review queue instead of guessing.")])}
</div></section>
'''
    html += tail_sections(s, "For anyone with more than one account.",
        "BankBalance comes from a simple problem we kept seeing: knowing your total cash means opening five banking apps.",
        ["People with accounts at several Nigerian banks", "Anyone holding both naira and domiciliary accounts", "Small business owners who check cash daily", "Users who won't share bank logins with third-party apps"],
        "BankBalance is in development and not yet publicly available. The preview above is illustrative, with fictional figures. Use the form on our homepage to hear when it launches.")
    html += cta("Want to know the moment BankBalance launches?", '<a href="/#contact" class="btn btn-sig">Get notified <span class="arr">→</span></a>')
    html += footer()
    write("products/bankbalance.html", html)

# ═════════════ FINANCE FLOW ═════════════
def finance_flow():
    s = "finance-flow"
    shots = [("ff-home", "Home · quick log"), ("ff-stats-breakdown", "Stats · breakdown"), ("ff-budgets", "Budgets"), ("ff-projects", "Projects"), ("ff-project-detail", "Project detail"), ("ff-projects-dark", "Projects · dark"), ("ff-dashboard", "Home"), ("ff-stats", "Stats"), ("ff-transactions", "History"), ("ff-budgets-dark", "Budgets · dark"), ("ff-dashboard-dark", "Home · dark"), ("ff-stats-dark", "Stats · dark"), ("ff-transactions-dark", "History · dark")]
    strip = "".join(f'<figure class="rv" style="--d:{i*.06}s"><div class="phone"><div class="scr"><img src="/assets/shots/{f}.webp" alt="Finance Flow {c} screen" loading="lazy" width="600" height="1298"></div></div><figcaption>{c}</figcaption></figure>' for i, (f, c) in enumerate(shots))
    demos = json.dumps([
        {"t": "5k fuel cash", "o": [["Amount", "₦5,000"], ["Category", "Fuel"], ["Account", "Cash"], ["Type", "Expense"]]},
        {"t": "+250k salary", "o": [["Amount", "₦250,000"], ["Category", "Salary"], ["Type", "Income"]]},
        {"t": "12k lunch with team", "o": [["Amount", "₦12,000"], ["Category", "Food &amp; Dining"], ["Note", "with team"]]},
    ]).replace('"', "&quot;")
    widgets = [
        ("Balance", "Total balance", "Your total balance at a glance.", True, False),
        ("Left to spend", "₦7k / day", "What's left this month and your daily allowance.", False, True),
        ("Balance, in &amp; out", "This period", "Balance with income and spending this period.", False, False),
        ("Budgets", "Top categories", "Overall budget use and your top categories.", False, True),
        ("Recent", "Latest entries", "Your most recent transactions.", False, False),
        ("Accounts", "Every account", "Balances of each account.", False, False),
        ("Quick add", "One tap", "Add an expense or income, or jump to Budgets or Stats.", True, False),
        ("Summary", "The full picture", "A larger summary of your month.", False, False),
    ]
    wd = "".join(f'<div class="wd{" hl" if hl else ""} rv" style="--d:{(i%4)*.06}s"><span class="wl">{l}</span><div><b>{b}</b><p>{p}</p>{"<div class=wbar><i></i></div>" if bar else ""}</div></div>' for i, (l, b, p, hl, bar) in enumerate(widgets))
    def grp(icon, kicker, title, items):
        li = "".join(f"<li><b>{a}</b>{b}</li>" for a, b in items)
        return f'<div class="ffg rv"><div class="hd"><span class="ic">{ico(icon)}</span><div><span>{kicker}</span><h3>{title}</h3></div></div><ul>{li}</ul></div>'
    faq = [
        ("How do I install Finance Flow?", "Download the APK from this page and open it on your Android phone. Android will ask you to allow installs from your browser once. A Google Play listing is coming; until then the direct download is the way to get it."),
        ("Does it need my bank login?", "No. Finance Flow never asks for bank logins, PINs or OTPs. You enter transactions yourself, import a statement file, or, in the Full build, let it read the bank alerts already on your phone."),
        ("Where is my data stored?", "On your phone. Finance Flow works offline and keeps your records locally. You can export a backup file at any time and restore it later; restores merge records without creating duplicates."),
        ("What's the difference between the Standard and Full builds?", "Standard never asks for notification access. Full adds Bank Alerts, the Wi-Fi desktop editor and the optional AI assistant, which need extra permissions. You choose the one you're comfortable with."),
        ("Which statement files can it import?", "CSV, TSV, TXT, Excel (XLSX) and PDF statements. You review what was read before anything is saved."),
        ("Does the AI assistant cost anything?", "The assistant is optional and off by default. It uses your own Claude API key, so it only runs, and you only pay your provider, if you choose to set it up."),
        ("Can I use it for a small business?", "Yes. Projects with budgets and commitments, multiple accounts, transfers, receipts and reconciliation make it suitable for sole traders and small teams as well as personal use."),
    ]
    faq_html = "".join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)
    faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    app_ld = json.dumps({"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Finance Flow", "operatingSystem": "Android", "applicationCategory": "FinanceApplication", "publisher": {"@type": "Organization", "name": "Prolion Ltd"}, "description": "A personal and small-business money manager for Android: quick add, budgets, projects, widgets, statement import and backups."})
    extra = f'\n<script type="application/ld+json">{app_ld}</script>\n<script type="application/ld+json">{faq_ld}</script>'
    html = head("Finance Flow — money manager for Android · Prolion Ltd",
                "Finance Flow is an Android money manager for individuals and small businesses: one-line quick add, budgets that pace your spending, projects, home-screen widgets, statement import, bank alerts, PIN lock and offline backups.", "/products/finance-flow", extra, cls="theme-finance-flow")
    html += header("products")
    html += p_hero(s, "Your money, every account, <span style=\"background:linear-gradient(120deg,#5FD3A0,#126B52);-webkit-background-clip:text;background-clip:text;color:transparent\">one view.</span>",
        "Finance Flow is a complete money manager for Android, for your personal finances or a small business. Log a transaction in one line, see what's left to spend today, and keep every account, budget and project in one place, all on your phone.",
        '<a href="https://github.com/ukchike/FinanceFlow/releases/latest/download/FinanceFlow.apk" class="btn btn-sig" rel="noopener">Download for Android (APK) <span class="arr">↓</span></a><a href="#tour" class="btn btn-ghost">Take the tour</a><p class="dl-note">Android 5+ · direct download, about 31 MB · <a href="https://github.com/ukchike/FinanceFlow/releases/latest/download/FinanceFlow-Full.apk" rel="noopener">Full edition (41 MB)</a> adds bank alerts, desktop editor and AI assistant · Coming to Google Play</p>',
        '''<div class="phones-hero">
          <div class="phone back"><div class="scr" data-cycle="3600"><img class="on" src="/assets/shots/ff-budgets-dark.webp" alt="" width="600" height="1298"><img src="/assets/shots/ff-stats-dark.webp" alt="" width="600" height="1298"></div></div>
          <div class="phone front"><div class="scr" data-cycle="3200"><img class="on" src="/assets/shots/ff-dashboard-dark.webp" alt="Finance Flow home screen" width="600" height="1298"><img src="/assets/shots/ff-dashboard.webp" alt="" width="600" height="1298"><img src="/assets/shots/ff-transactions.webp" alt="" width="600" height="1298"></div></div>
        </div>''')
    html += specs([("Platform", "Android"), ("Works", "Offline · on-device"), ("Widgets", "8 home-screen"), ("Imports", "CSV · XLSX · PDF")])
    html += f'''<section class="sec dark" id="tour" style="margin-top:4rem"><div class="grid-bg"></div><div class="wrap split" style="position:relative">
  <div>
    <span class="eb">Quick add</span>
    <h2 style="margin:.9rem 0 .9rem">Type it the way you'd say it.</h2>
    <p class="lead">Finance Flow reads plain shorthand. Type “5k fuel cash” and it fills in the amount, category and account. It takes about two seconds, which is why people actually keep it up.</p>
  </div>
  <div>
    <div class="qa" data-qa="#qaOut" data-demos="{demos}"><span class="bolt">⚡</span><span class="typed"></span><span class="caret"></span><span class="send">{ico("check")}</span></div>
    <div class="qa-out" id="qaOut" aria-live="polite"></div>
    <p class="cap">Demonstration of the quick-add field on the Home screen.</p>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="shead"><span class="eb">The app</span><h2>Five screens that do most of the work.</h2><p class="lead">Real screens from the Android app, shown with its built-in sample data.</p></div>
  <div class="gal" data-gal>
    <div class="gal-tabs" role="tablist" aria-label="Finance Flow screens">
      <button class="gal-tab" role="tab" aria-selected="true" aria-controls="fg0"><b>Home</b><span>Total balance, what's left to spend this month with a daily allowance, and one-tap logging for your most-used categories.</span></button>
      <button class="gal-tab" role="tab" aria-selected="false" aria-controls="fg1"><b>Stats</b><span>Where the money went by category and sub-category, compared with last month on the same days.</span></button>
      <button class="gal-tab" role="tab" aria-selected="false" aria-controls="fg2"><b>History</b><span>Every transaction, searchable and filterable, in a list or a calendar, with receipts, review and bulk edit.</span></button>
      <button class="gal-tab" role="tab" aria-selected="false" aria-controls="fg3"><b>Budgets</b><span>Monthly budgets that tell you if you're on pace, ahead of pace or over, and how much you can spend per day.</span></button>
      <button class="gal-tab" role="tab" aria-selected="false" aria-controls="fg4"><b>Projects</b><span>Ring-fence money for a renovation or an event: budget, funding received, open commitments, linked spending and a pace chart.</span></button>
    </div>
    <div class="gal-view rv-s"><div class="gal-stack">
      <div id="fg0" role="tabpanel" class="on"><div class="phone solo" style="animation:none"><div class="scr"><img class="on" src="/assets/shots/ff-dashboard.webp" alt="Finance Flow home screen" loading="lazy" width="600" height="1298"></div></div></div>
      <div id="fg1" role="tabpanel"><div class="phone solo" style="animation:none"><div class="scr"><img class="on" src="/assets/shots/ff-stats.webp" alt="Finance Flow stats screen" loading="lazy" width="600" height="1298"></div></div></div>
      <div id="fg2" role="tabpanel"><div class="phone solo" style="animation:none"><div class="scr"><img class="on" src="/assets/shots/ff-transactions.webp" alt="Finance Flow transaction history" loading="lazy" width="600" height="1298"></div></div></div>
      <div id="fg3" role="tabpanel"><div class="phone solo" style="animation:none"><div class="scr"><img class="on" src="/assets/shots/ff-budgets-dark.webp" alt="Finance Flow budgets screen in dark mode" loading="lazy" width="600" height="1298"></div></div></div>
      <div id="fg4" role="tabpanel"><div class="phone solo" style="animation:none"><div class="scr"><img class="on" src="/assets/shots/ff-projects.webp" alt="Finance Flow projects screen" loading="lazy" width="600" height="1298"></div></div></div>
    </div></div>
  </div>
</div></section>

<section class="sec alt"><div class="wrap">
  <div class="shead"><span class="eb">Everything inside</span><h2>Built to be the only money app you need.</h2></div>
  <div class="ff-groups">
    {grp("zap", "Capture", "Get it in, fast", [("One-line quick add", "Shorthand like “5k fuel cash” becomes a complete transaction."), ("Statement import", "Bring in CSV, TSV, TXT, Excel or PDF statements and review them before saving."), ("Bank alerts (Full build)", "Optionally reads the bank alerts already on your phone and drafts the transaction for you."), ("Receipts &amp; splits", "Attach a photo of the receipt and split one payment across categories.")])}
    {grp("target", "Plan", "Spend on purpose", [("Budgets that pace you", "See if each budget is on pace, and what you can spend per day for the rest of the month."), ("Goals", "Set savings goals and track progress toward them."), ("Recurring &amp; scheduled", "Recurring bills and scheduled payments, with optional reminders before they fall due."), ("Projects &amp; commitments", "Group spending under a project such as a renovation or an event, with its own budget, funding and commitments.")])}
    {grp("chart", "Understand", "Know where it went", [("Stats by category", "Breakdowns by category and sub-category, with month-on-month comparison."), ("List or calendar", "View history as a list or as a calendar of daily spending."), ("Multiple accounts &amp; transfers", "Cash, bank and savings accounts, with transfers between them that don't distort spending."), ("Reconciliation", "Check your recorded balance against what the bank says, and fix the difference.")])}
    {grp("lock", "Control", "Your data stays yours", [("PIN &amp; biometric lock", "Lock the app with a PIN or your fingerprint."), ("Offline &amp; on-device", "Works without internet; your records live on your phone."), ("Backup &amp; restore", "Export a backup file and restore it later. Restores merge by record and never duplicate."), ("Light, dark &amp; your accent", "Light and dark themes, and an accent colour you choose.")])}
  </div>
</div></section>

<section class="sec white"><div class="wrap split">
  <div>
    <span class="eb">Home-screen widgets</span>
    <h2 style="margin:.9rem 0 .9rem">Your numbers, without opening the app.</h2>
    <p class="lead">Eight widgets put your balance, daily allowance, budgets and recent transactions on your home screen. There's also a Quick Settings tile to add a transaction from anywhere.</p>
  </div>
  <div class="widgets">{wd}</div>
</div></section>

<section class="sec dark"><div class="grid-bg"></div><div class="wrap" style="position:relative">
  <div class="shead"><span class="eb">For power users</span><h2>Bigger screen, smarter answers.</h2><p class="lead">Two optional extras in the Full build, both off until you turn them on.</p></div>
  <div class="ff-groups">
    <div class="ffg rv" style="background:var(--night-2);border-color:var(--line-inv-2)"><div class="hd"><span class="ic" style="background:var(--grad);color:#fff">{ico("wifi")}</span><div><span style="color:var(--t-inv-faint)">Wi-Fi desktop editor</span><h3>Edit on your laptop</h3></div></div><p style="color:var(--t-inv-mute)">Open a page on a laptop on the same Wi-Fi, enter the pairing code shown in the app, and edit your records on a full keyboard and screen. Every request is encrypted with keys derived from that code, and the phone stays the single source of truth.</p></div>
    <div class="ffg rv" style="background:var(--night-2);border-color:var(--line-inv-2);--d:.08s"><div class="hd"><span class="ic" style="background:var(--grad);color:#fff">{ico("spark")}</span><div><span style="color:var(--t-inv-faint)">AI assistant</span><h3>Ask about your money</h3></div></div><p style="color:var(--t-inv-mute)">An optional assistant that uses your own Claude API key. Ask “How much did I spend on transport since January?” or “Which subscriptions cost the most?”, or have it fix miscategorised transactions. It stays off until you add a key.</p></div>
  </div>
</div></section>

<section class="sec dark" style="padding-top:0"><div class="wrap">
  <div class="shead"><span class="eb">Gallery</span><h2>Light or dark, it's your call.</h2></div>
  <div class="strip" tabindex="0" aria-label="Finance Flow screenshots, scroll sideways">{strip}</div>
  <p class="cap">Screens from the Android app with its built-in sample data. Swipe or scroll sideways for more.</p>
</div></section>

<section class="sec white"><div class="wrap">
  <div class="shead c"><span class="eb">Privacy</span><h2>No bank logins. No account to create.</h2><p class="lead">Finance Flow keeps your records on your phone. It never asks for bank credentials, works offline, and only uses extra permissions for features you choose to switch on.</p></div>
  <div class="feats">{"".join(f'<div class="ft-c rv" style="--d:{i*.08}s"><span class="ic">{ico(ic)}</span><h3>{h}</h3><p>{p}</p></div>' for i, (ic, h, p) in enumerate([("phone", "On-device storage", "Your transactions, budgets and projects are stored locally on your phone."), ("shield", "Two builds, your choice", "The Standard build never requests notification access; the Full build adds Bank Alerts for those who want them."), ("download", "Leave any time", "Export your full records as a backup file whenever you like.")]))}</div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="shead c"><span class="eb">Questions</span><h2>Finance Flow, answered.</h2></div>
  <div class="faq">{faq_html}</div>
</div></section>
'''
    html += tail_sections(s, "For anyone who wants to know where the money goes.",
        "Finance Flow is built by Prolion Ltd. It started as the tool we wanted for our own money: fast enough to keep up with, detailed enough for a small business.",
        ["Individuals managing personal finances and savings goals", "Sole traders and small businesses tracking cash and projects", "Households running a budget across several accounts", "Anyone moving off a spreadsheet onto their phone", "People who won't give a money app their bank login"],
        "Finance Flow is available now as a direct Android download and is coming to Google Play.")
    html += cta("Get Finance Flow today.", '<a href="https://github.com/ukchike/FinanceFlow/releases/latest/download/FinanceFlow.apk" class="btn btn-sig" rel="noopener">Download for Android (APK) <span class="arr">↓</span></a><a href="#tour" class="btn btn-ghost">Back to the tour</a>')
    html += footer()
    write("products/finance-flow.html", html)

home(); credotax(); prixum(); bankbalance(); finance_flow()
print("built 5 pages")
