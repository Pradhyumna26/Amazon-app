"""Shopzon: Amazon-style demo store in Streamlit. Run: streamlit run streamlit_app.py"""
import random
from datetime import datetime
import streamlit as st

st.set_page_config(page_title="Shopzon", page_icon="🛒", layout="wide")

st.markdown("""<style>
:root{color-scheme:light}
#MainMenu,footer,header[data-testid="stHeader"]{display:none}
.stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"],section[data-testid="stSidebar"]{background:#fff;color:#111}
section[data-testid="stSidebar"]{border-right:1px solid #e5e7eb}
.block-container{max-width:1280px;padding:1rem 1.5rem 2.5rem}
html,body,p,span,label,li,summary{color:#111}
h1,h2,h3,h4{font-weight:600;letter-spacing:-.01em;color:#111}
hr{margin:1rem 0;border-color:#e5e7eb}
.topbar{display:flex;justify-content:space-between;align-items:center;padding:4px 0 14px;border-bottom:1px solid #e5e7eb;margin-bottom:12px}
.logo{font-size:28px;font-weight:800;color:#111}.logo span{color:#ff9900}.tag{font-size:13px;color:#6b7280}
.hero{background:#fff;border:1px solid #e5e7eb;border-left:4px solid #ff9900;border-radius:12px;padding:28px;margin-bottom:18px}
.hero .ht{font-size:28px;font-weight:700;margin-bottom:4px}.hero .hp{color:#6b7280;font-size:16px}
[data-testid="stForm"],[data-testid="stExpander"],.st-key-buybox{background:#fff;border:1px solid #e5e7eb;border-radius:12px;padding:16px}
[data-testid="stExpander"]{padding:0}
input,textarea,[data-baseweb="input"],[data-baseweb="select"]>div,[data-baseweb="base-input"]{background:#fff!important;color:#111!important;border-color:#d1d5db!important;border-radius:8px}
[data-baseweb="popover"] *,[data-baseweb="menu"] *{background:#fff;color:#111}
button[data-testid="stBaseButton-secondary"],button[data-testid="stBaseButton-secondaryFormSubmit"]{background:#fff;color:#111;border:1px solid #d1d5db;border-radius:20px;font-weight:500}
button[data-testid="stBaseButton-secondary"]:hover,button[data-testid="stBaseButton-secondaryFormSubmit"]:hover{border-color:#ff9900;color:#c7511f;background:#fffaf0}
button[data-testid="stBaseButton-primary"],button[data-testid="stBaseButton-primaryFormSubmit"]{background:#ff9900;color:#111;border:1px solid #ff9900;border-radius:20px;font-weight:600}
button[data-testid="stBaseButton-primary"]:hover,button[data-testid="stBaseButton-primaryFormSubmit"]:hover{background:#e68a00;border-color:#e68a00;color:#111}
.st-key-navbar{border-bottom:1px solid #e5e7eb;padding-bottom:8px;margin-bottom:16px}
.st-key-navbar button[data-testid="stBaseButton-secondary"]{background:transparent;border:0;box-shadow:none;border-radius:8px}
.st-key-navbar button p{color:#374151;font-size:14px}
.st-key-navbar button[data-testid="stBaseButton-secondary"]:hover{background:#f3f4f6}.st-key-navbar button:hover p{color:#c7511f}
[class*="st-key-card_"]{background:#fff;border:1px solid #e5e7eb;border-radius:12px;padding:14px;height:100%;transition:box-shadow .15s}
[class*="st-key-card_"]:hover{box-shadow:0 4px 14px rgba(0,0,0,.08)}
.pimg{font-size:62px;text-align:center;background:#f9fafb;border-radius:8px;padding:14px 0;margin-bottom:8px}
.pname{font-size:14px;line-height:1.35;height:3.9em;overflow:hidden;font-weight:500}
.stars{color:#f90;font-size:14px}.stars span{color:#d1d5db}.stars b{color:#007185;font-weight:500}
.price{font-size:24px;font-weight:600;margin-top:2px}.sub{font-size:13px;color:#6b7280;margin-bottom:8px}
.mrp{text-decoration:line-through}.off{color:#cc0c39;font-weight:600}
.stTabs [aria-selected="true"]{color:#c7511f}
[data-testid="stToastContainer"]{top:16px!important;bottom:auto!important;right:16px!important;left:auto!important;align-items:flex-end}
[data-testid="stToast"]{background:#fff;border:1px solid #e5e7eb;border-left:4px solid #067d62;border-radius:6px;box-shadow:0 6px 20px rgba(0,0,0,.15);min-width:280px;max-width:380px}
[data-testid="stToast"] *{color:#111}
</style>""", unsafe_allow_html=True)

CATEGORIES = {
    "smartphones": ("Smartphones", "📱"), "earphones": ("Earphones & Headphones", "🎧"),
    "tablets": ("Tablets", "📲"), "laptops": ("Laptops", "💻"),
    "computers": ("Desktops & Monitors", "🖥️"), "tvs": ("Televisions", "📺"),
    "watches": ("Smartwatches", "⌚"), "accessories": ("Accessories", "🔌"),
    "cameras": ("Cameras", "📷"), "gaming": ("Gaming", "🎮"),
}
# (name, brand, category, price INR, mrp INR, rating): SAMPLE data, edit freely
RAW = [
    ("Samsung Galaxy S24 Ultra 5G (12GB/256GB)", "Samsung", "smartphones", 109999, 134999, 4.5),
    ("Samsung Galaxy S24 5G (8GB/128GB)", "Samsung", "smartphones", 62999, 79999, 4.4),
    ("Samsung Galaxy S23 FE 5G (8GB/128GB)", "Samsung", "smartphones", 32999, 59999, 4.3),
    ("Samsung Galaxy A55 5G (8GB/128GB)", "Samsung", "smartphones", 36999, 42999, 4.2),
    ("Samsung Galaxy M35 5G (6GB/128GB)", "Samsung", "smartphones", 16999, 24999, 4.1),
    ("Apple iPhone 15 (128GB)", "Apple", "smartphones", 66900, 79900, 4.6),
    ("Apple iPhone 15 Pro Max (256GB)", "Apple", "smartphones", 148900, 159900, 4.6),
    ("OnePlus 12 5G (12GB/256GB)", "OnePlus", "smartphones", 61999, 69999, 4.4),
    ("OnePlus Nord CE4 (8GB/128GB)", "OnePlus", "smartphones", 22999, 26999, 4.2),
    ("Google Pixel 8a (8GB/128GB)", "Google", "smartphones", 52999, 52999, 4.3),
    ("Redmi Note 13 Pro+ 5G (8GB/256GB)", "Xiaomi", "smartphones", 27999, 33999, 4.2),
    ("realme Narzo 70 Pro 5G (8GB/128GB)", "realme", "smartphones", 17999, 21999, 4.1),
    ("Apple AirPods Pro (2nd Gen) USB-C", "Apple", "earphones", 21900, 26900, 4.5),
    ("Samsung Galaxy Buds2 Pro", "Samsung", "earphones", 8999, 17999, 4.2),
    ("Sony WH-1000XM5 Wireless Headphones", "Sony", "earphones", 26990, 34990, 4.4),
    ("boAt Airdopes 141 TWS Earbuds", "boAt", "earphones", 1099, 4490, 4.0),
    ("OnePlus Nord Buds 2r", "OnePlus", "earphones", 1699, 2299, 4.1),
    ("JBL Tune 760NC Wireless Headphones", "JBL", "earphones", 4999, 8999, 4.2),
    ("Apple iPad (10th Gen) 64GB Wi-Fi", "Apple", "tablets", 33900, 39900, 4.6),
    ("Samsung Galaxy Tab S9 FE 128GB", "Samsung", "tablets", 29999, 44999, 4.3),
    ("Samsung Galaxy Tab A9+ 5G", "Samsung", "tablets", 16999, 24999, 4.1),
    ("Lenovo Tab M10 (3rd Gen)", "Lenovo", "tablets", 13999, 22000, 4.0),
    ("Apple MacBook Air M2 (8GB/256GB)", "Apple", "laptops", 89900, 114900, 4.7),
    ("HP Pavilion 15 Intel Core i5 13th Gen", "HP", "laptops", 59990, 78000, 4.2),
    ("Dell Inspiron 15 Intel Core i5 16GB", "Dell", "laptops", 54990, 71000, 4.1),
    ("ASUS Vivobook 15 Ryzen 5 16GB", "ASUS", "laptops", 42990, 61990, 4.2),
    ("Lenovo IdeaPad Slim 3 Core i3", "Lenovo", "laptops", 33990, 52990, 4.0),
    ("ASUS TUF Gaming F15 RTX 4050", "ASUS", "laptops", 74990, 99990, 4.3),
    ("Apple iMac 24-inch M3", "Apple", "computers", 134900, 134900, 4.6),
    ("Dell 24 Monitor FHD 75Hz", "Dell", "computers", 8499, 12999, 4.3),
    ("LG UltraGear 27 inch QHD 165Hz Monitor", "LG", "computers", 21999, 34999, 4.4),
    ("HP All-in-One Desktop Core i5", "HP", "computers", 64990, 82000, 4.1),
    ("Samsung 43 inch Crystal 4K Smart TV", "Samsung", "tvs", 29990, 49900, 4.2),
    ("Sony Bravia 55 inch 4K Google TV", "Sony", "tvs", 68990, 89900, 4.5),
    ("LG 43 inch 4K UHD Smart TV", "LG", "tvs", 28990, 52990, 4.3),
    ("Apple Watch Series 9 (GPS, 45mm)", "Apple", "watches", 41900, 44900, 4.6),
    ("Samsung Galaxy Watch6 (44mm)", "Samsung", "watches", 22999, 36999, 4.2),
    ("Noise ColorFit Pro 5 Smartwatch", "Noise", "watches", 3999, 8999, 4.0),
    ("Anker 20W USB-C Fast Charger", "Anker", "accessories", 1299, 1999, 4.4),
    ("Samsung 25W Super Fast Charger", "Samsung", "accessories", 1299, 1999, 4.3),
    ("Logitech MX Master 3S Mouse", "Logitech", "accessories", 8995, 10995, 4.6),
    ("Samsung T7 1TB Portable SSD", "Samsung", "accessories", 8499, 14999, 4.5),
    ("Canon EOS R50 Mirrorless Camera", "Canon", "cameras", 68995, 79995, 4.5),
    ("GoPro HERO12 Black", "GoPro", "cameras", 34990, 44990, 4.4),
    ("Sony PlayStation 5 Slim", "Sony", "gaming", 49990, 54990, 4.7),
    ("Xbox Series S 512GB", "Microsoft", "gaming", 29990, 34990, 4.5),
]
PRODUCTS = [dict(id=i + 1, name=n, brand=b, cat=c, price=p, mrp=m, rating=r,
                 icon=CATEGORIES[c][1], off=round((1 - p / m) * 100))
            for i, (n, b, c, p, m, r) in enumerate(RAW)]
BY_ID = {p["id"]: p for p in PRODUCTS}

S = st.session_state
for k, v in dict(page="home", q="", cat="", pid=1, cart={}, wish=[], orders=[], done=None, toast=None).items():
    S.setdefault(k, v)


def inr(v):
    s = str(int(v))
    if len(s) > 3:
        head, tail, parts = s[:-3], s[-3:], []
        while len(head) > 2:
            parts.insert(0, head[-2:]); head = head[:-2]
        s = ",".join(([head] if head else []) + parts + [tail])
    return "₹" + s


def go(page, **kw):
    S.update(page=page, **kw)


def add(pid, qty=1, buy=False):
    S.done = None
    S.cart[pid] = min(S.cart.get(pid, 0) + qty, 10)
    if buy:
        go("checkout")  # "Buy Now" goes straight to checkout
    else:
        S.toast = f"{BY_ID[pid]['name']} added to cart"  # stay on the same page, just notify


def wish(pid):
    if pid not in S.wish:
        S.wish.append(pid)
    go("wishlist")


def card(p, ctx):
    with st.container(key="card_" + "".join(c for c in ctx if c.isalnum()) + str(p["id"])):
        full = int(p["rating"])
        st.markdown(
            f"<div class='pimg'>{p['icon']}</div><div class='pname'>{p['name']}</div>"
            f"<div class='stars'>{'★' * full}<span>{'★' * (5 - full)}</span> <b>{p['rating']}</b></div>"
            f"<div class='price'>{inr(p['price'])}</div><div class='sub'><span class='mrp'>{inr(p['mrp'])}</span>"
            + (f" <span class='off'>{p['off']}% off</span>" if p["off"] else "") + "</div>", unsafe_allow_html=True)
        a, b = st.columns(2)
        a.button("View", key=f"v{ctx}{p['id']}", on_click=go, args=("product",), kwargs=dict(pid=p["id"]), use_container_width=True)
        b.button("Add", key=f"a{ctx}{p['id']}", on_click=add, args=(p["id"],), use_container_width=True)


def grid(items, ctx, n=4):
    for i in range(0, len(items), n):
        for col, p in zip(st.columns(n), items[i:i + n]):
            with col:
                card(p, ctx)


def listing(items, title):
    st.subheader(title)
    with st.sidebar:
        st.header("Filters")
        brands = st.multiselect("Brand", sorted({p["brand"] for p in items}), key="fb" + title)
        lo, hi = min([p["price"] for p in items] or [0]), max([p["price"] for p in items] or [1])
        rng = st.slider("Price (₹)", lo, hi, (lo, hi), key="fp" + title) if lo < hi else (lo, hi)
        rating = st.selectbox("Customer review", ["Any", "4★ & up"], key="fr" + title)
        deals = st.checkbox("Deals (20%+ off)", key="fd" + title)
        sort = st.selectbox("Sort by", ["Featured", "Price: low to high", "Price: high to low", "Avg. rating"], key="fs" + title)
    items = [p for p in items if (not brands or p["brand"] in brands) and rng[0] <= p["price"] <= rng[1]
             and (rating == "Any" or p["rating"] >= 4) and (not deals or p["off"] >= 20)]
    key = {"Price: low to high": lambda p: p["price"], "Price: high to low": lambda p: -p["price"],
           "Avg. rating": lambda p: -p["rating"]}.get(sort)
    items = sorted(items, key=key) if key else items
    st.caption(f"{len(items)} results")
    if items:
        grid(items, title)
    else:
        st.info("No results. Try a shorter search like 'samsung' or 'laptop'.")


def search(q, cat=""):
    toks = q.lower().split()
    return [p for p in PRODUCTS if (not cat or p["cat"] == cat)
            and all(t in f'{p["name"]} {p["brand"]} {CATEGORIES[p["cat"]][0]}'.lower() for t in toks)]


def invoice_pdf(o):
    """Builds a one-page PDF invoice with plain Python (no extra packages). Returns bytes."""
    widths = {**dict.fromkeys("0123456789", .556), " ": .278, ",": .278, ".": .278, "-": .333}
    lat = lambda s: str(s).encode("latin-1", "replace").decode("latin-1")
    money = lambda v: "Rs. " + inr(v)[1:]
    pages = [[]]
    col = lambda c: " ".join(f"{x / 255:.3f}" for x in c)

    def rect(x, y, w, h, c):
        pages[-1].append(f"{col(c)} rg {x} {y} {w} {h} re f")

    def rule(x1, x2, y, c, wd=1):
        pages[-1].append(f"{col(c)} RG {wd} w {x1} {y} m {x2} {y} l S")

    def text(x, y, s, size=10, bold=False, c=(17, 17, 17), align="l"):
        s = lat(s)
        w = sum(widths.get(ch, .68 if ch.isupper() else .52) for ch in s) * size * (1.12 if bold else 1)
        x = x - w if align == "r" else x - w / 2 if align == "c" else x
        s = s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
        pages[-1].append(f"BT /{'F2' if bold else 'F1'} {size} Tf {col(c)} rg {x:.1f} {y} Td ({s}) Tj ET")

    W, G = (255, 255, 255), (107, 114, 128)
    rect(0, 757, 595, 85, (19, 25, 33))
    text(40, 790, "shopzon.in", 26, True, W); text(549, 792, "INVOICE", 16, True, W, "r")
    text(40, 725, "Billed to / Ship to", 10, True); text(330, 725, "Invoice details", 10, True)
    for i, s in enumerate([o["name"], o["addr"], f"{o['city']} - {o['pin']}"]):
        text(40, 709 - 15 * i, s)
    for i, s in enumerate([f"Invoice no: {o['id']}", f"Date: {o['date']}", f"Payment: {o['pay']}", "Status: Order confirmed"]):
        text(330, 709 - 15 * i, s)
    y = 625
    rect(40, y - 7, 515, 24, (35, 47, 62))
    for x, s, a in [(48, "#", "l"), (70, "Item", "l"), (395, "Qty", "c"), (474, "Unit price", "r"), (549, "Amount", "r")]:
        text(x, y, s, 10, True, W, a)
    for i, (name, qty, price) in enumerate(o["lines"], 1):
        y -= 24
        if y < 110:
            pages.append([]); y = 790
        if i % 2:
            rect(40, y - 7, 515, 24, (244, 244, 244))
        text(48, y, i, 9.5); text(70, y, lat(name)[:50], 9.5); text(395, y, qty, 9.5, align="c")
        text(474, y, money(price), 9.5, align="r"); text(549, y, money(price * qty), 9.5, align="r")
    y -= 34
    for label, v in [("Subtotal", money(o["total"])), ("Delivery", "FREE")]:
        text(474, y, label, align="r"); text(549, y, v, align="r"); y -= 18
    rule(330, 555, y + 6, (255, 153, 0), 1.5)
    y -= 12
    text(474, y, "Total payable", 12, True, align="r"); text(549, y, money(o["total"]), 12, True, align="r")
    for i, s in enumerate(["All prices are in Indian Rupees (INR) and inclusive of taxes.",
                           "This is a demo invoice from a learning project and is not a legal tax document.",
                           "Thank you for shopping with Shopzon."]):
        text(297, y - 50 - 13 * i, s, 8.5, c=G, align="c")

    out, offs = bytearray(b"%PDF-1.4\n"), []

    def obj(body):
        offs.append(len(out))
        out.extend(f"{len(offs)} 0 obj\n".encode() + body + b"\nendobj\n")

    n = len(pages)
    obj(b"<< /Type /Catalog /Pages 2 0 R >>")
    obj(f"<< /Type /Pages /Kids [{' '.join(f'{5 + 2 * i} 0 R' for i in range(n))}] /Count {n} >>".encode())
    obj(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>")
    obj(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>")
    for i, cmds in enumerate(pages):
        obj(f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> "
            f"/Contents {6 + 2 * i} 0 R >>".encode())
        data = "\n".join(cmds).encode("latin-1")
        obj(f"<< /Length {len(data)} >>\nstream\n".encode() + data + b"\nendstream")
    xref = len(out)
    out.extend(f"xref\n0 {len(offs) + 1}\n0000000000 65535 f \n".encode())
    for p in offs:
        out.extend(f"{p:010d} 00000 n \n".encode())
    out.extend(f"trailer\n<< /Size {len(offs) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF".encode())
    return bytes(out)


# ---------------- header ----------------
if S.toast:
    st.toast(S.toast, icon="✅")
    S.toast = None
st.markdown("<div class='topbar'><div class='logo'>shop<span>zon</span>.in</div><div class='tag'>📍 Deliver to India</div></div>", unsafe_allow_html=True)
with st.form("search", border=False):
    c1, c2, c3 = st.columns([2, 7, 1])
    cat = c1.selectbox("Category", [""] + list(CATEGORIES), format_func=lambda k: CATEGORIES[k][0] if k else "All", label_visibility="collapsed")
    q = c2.text_input("Search", placeholder="Search Samsung S24 Ultra, iPhone, laptops...", label_visibility="collapsed")
    if c3.form_submit_button("🔍 Search"):
        go("search", q=q, cat=cat)
        st.rerun()
nav = [("Home", "home"), ("Today's Deals", "deals"), ("Best Sellers", "best"), (f"Cart ({sum(S.cart.values())})", "cart"),
       (f"Wish List ({len(S.wish)})", "wishlist"), ("Orders", "orders"), ("Sign in", "signin"), ("Help", "help")]
with st.container(key="navbar"):
    for col, (label, pg) in zip(st.columns(len(nav)), nav):
        col.button(label, key="nav" + pg, on_click=go, args=(pg,), use_container_width=True)
with st.expander("☰ All categories"):
    for col, (k, (name, icon)) in zip(st.columns(5), list(CATEGORIES.items())[:5]):
        col.button(f"{icon} {name}", key="c1" + k, on_click=go, args=("search",), kwargs=dict(q="", cat=k), use_container_width=True)
    for col, (k, (name, icon)) in zip(st.columns(5), list(CATEGORIES.items())[5:]):
        col.button(f"{icon} {name}", key="c2" + k, on_click=go, args=("search",), kwargs=dict(q="", cat=k), use_container_width=True)
st.divider()

# ---------------- pages ----------------
pg = S.page
if pg == "home":
    st.markdown("<div class='hero'><div class='ht'>Everything electronic, one search away</div><div class='hp'>Phones, laptops, earphones, tablets, TVs and more.</div></div>", unsafe_allow_html=True)
    st.subheader("Today's deals")
    grid(sorted(PRODUCTS, key=lambda p: -p["off"])[:8], "h1")
    st.subheader("Best sellers")
    grid(sorted(PRODUCTS, key=lambda p: -p["rating"])[:8], "h2")
elif pg == "search":
    title = f'Results for "{S.q}"' if S.q else (CATEGORIES[S.cat][0] if S.cat else "All products")
    listing(search(S.q, S.cat), title)
elif pg == "deals":
    listing(sorted(PRODUCTS, key=lambda p: -p["off"]), "Today's Deals")
elif pg == "best":
    listing(sorted(PRODUCTS, key=lambda p: -p["rating"]), "Best Sellers")
elif pg == "product":
    p = BY_ID[S.pid]
    a, b, c = st.columns([1, 2, 1])
    a.markdown(f"<div style='font-size:130px;text-align:center'>{p['icon']}</div>", unsafe_allow_html=True)
    b.header(p["name"])
    b.caption(f"{'★' * int(p['rating'])} {p['rating']} · Brand: {p['brand']} · {CATEGORIES[p['cat']][0]}")
    b.markdown(f"## {inr(p['price'])}")
    b.caption(f"M.R.P. ~~{inr(p['mrp'])}~~ · {p['off']}% off")
    with c.container(key="buybox"):
        st.markdown(f"### {inr(p['price'])}")
        st.success("In stock · FREE delivery")
        qty = st.selectbox("Qty", range(1, 11), key="qty")
        st.button("Add to Cart", on_click=add, args=(p["id"], qty), use_container_width=True)
        st.button("Buy Now", type="primary", on_click=add, args=(p["id"], qty, True), use_container_width=True)
        st.button("♡ Add to Wish List", on_click=wish, args=(p["id"],), use_container_width=True)
    st.subheader("Related items")
    grid([x for x in PRODUCTS if x["cat"] == p["cat"] and x["id"] != p["id"]][:4], "rel")
elif pg == "cart":
    st.subheader("Shopping Cart")
    if not S.cart:
        st.info("Your cart is empty.")
    for pid in list(S.cart):
        p = BY_ID[pid]
        a, b, c = st.columns([6, 2, 2])
        a.markdown(f"{p['icon']} **{p['name']}**")
        n = b.number_input("Qty", 0, 10, S.cart[pid], key=f"q{pid}", label_visibility="collapsed")
        c.markdown(f"**{inr(p['price'] * n)}**")
        if n == 0:
            del S.cart[pid]; st.rerun()
        S.cart[pid] = n
    if S.cart:
        t = sum(BY_ID[i]["price"] * n for i, n in S.cart.items())
        st.markdown(f"### Subtotal ({sum(S.cart.values())} items): {inr(t)}")
        st.button("Proceed to Buy", type="primary", on_click=go, args=("checkout",))
elif pg == "checkout":
    if S.done:
        st.success(f"✅ Order placed! Order {S.done['id']} for {inr(S.done['total'])} arrives in 2-3 days.")
        st.download_button("⬇ Download invoice (PDF)", invoice_pdf(S.done), f"Invoice-{S.done['id']}.pdf",
                           "application/pdf", type="primary", key="dl-done")
        st.button("View your orders", on_click=go, args=("orders",))
    elif not S.cart:
        st.info("Your cart is empty.")
    else:
        t = sum(BY_ID[i]["price"] * n for i, n in S.cart.items())
        st.subheader("Checkout")
        st.caption("Demo only: nothing is charged.")
        with st.form("co"):
            name, addr = st.text_input("Full name"), st.text_input("Address")
            city, pin = st.text_input("City"), st.text_input("PIN code")
            pay = st.radio("Payment", ["Cash on delivery", "UPI", "Credit/Debit card"])
            st.markdown(f"**Order total: {inr(t)}** (delivery FREE)")
            if st.form_submit_button("Place your order", type="primary"):
                if name and addr and city and len(pin) == 6 and pin.isdigit():
                    o = dict(id=f"D{random.randint(100, 999)}-{random.randint(1000000, 9999999)}", total=t,
                             items=[f"{n} × {BY_ID[i]['name']}" for i, n in S.cart.items()],
                             lines=[(BY_ID[i]["name"], n, BY_ID[i]["price"]) for i, n in S.cart.items()],
                             name=name, addr=addr, city=city, pin=pin, pay=pay,
                             date=datetime.now().strftime("%d %b %Y, %I:%M %p"))
                    S.orders.append(o); S.done = o; S.cart = {}; st.rerun()
                else:
                    st.error("Fill in every field and enter a 6-digit PIN code.")
elif pg == "orders":
    st.subheader("Your Orders")
    if not S.orders:
        st.info("No orders yet.")
    for o in reversed(S.orders):
        with st.container(border=True):
            st.markdown(f"**{o['id']}** · {inr(o['total'])} · ✅ Confirmed")
            st.caption(", ".join(o["items"]))
            st.download_button("⬇ Invoice (PDF)", invoice_pdf(o), f"Invoice-{o['id']}.pdf", "application/pdf", key="dl" + o["id"])
elif pg == "wishlist":
    st.subheader("Your Wish List")
    if not S.wish:
        st.info("Your list is empty. Use 'Add to Wish List' on any product.")
    grid([BY_ID[i] for i in S.wish], "w")
elif pg == "signin":
    t1, t2 = st.tabs(["Sign in", "Create account"])
    with t1:
        with st.form("si"):
            st.text_input("Email or mobile phone number"); st.text_input("Password", type="password")
            if st.form_submit_button("Sign in", type="primary"):
                st.warning("Demo only: there is no database, so no one is signed in.")
    with t2:
        with st.form("reg"):
            st.text_input("Your name"); st.text_input("Mobile number or email"); st.text_input("New password", type="password")
            if st.form_submit_button("Continue"):
                st.warning("Demo only: accounts are not stored.")
    st.subheader("Your Account")
    for col, (t, d, to) in zip(st.columns(3), [("Your Orders", "Track and return items", "orders"),
                                               ("Your Wish List", "View saved items", "wishlist"),
                                               ("Customer Service", "Browse help topics", "help")]):
        with col.container(border=True):
            st.markdown(f"**{t}**"); st.caption(d)
            st.button("Open", key="acc" + to, on_click=go, args=(to,))
elif pg == "help":
    st.subheader("Customer Service")
    for q_, a_ in [("Where is my order?", "Open Orders to see status and delivery date."),
                   ("How do I return an item?", "Most items can be returned within 7 days of delivery."),
                   ("Is delivery free?", "Yes, all items in this demo ship free."),
                   ("Which payments are accepted?", "Cash on delivery, UPI, and cards.")]:
        with st.expander(q_):
            st.write(a_)

st.divider()
st.caption("Demo storefront for learning purposes. Not affiliated with Amazon. Prices are sample data.")
