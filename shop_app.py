"""Shopzon: Amazon-style demo store in Streamlit. Run: streamlit run streamlit_app.py"""
import random
import streamlit as st

st.set_page_config(page_title="Shopzon", page_icon="🛒", layout="wide")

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
for k, v in dict(page="home", q="", cat="", pid=1, cart={}, wish=[], orders=[], done=None).items():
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
    S.cart[pid] = min(S.cart.get(pid, 0) + qty, 10)
    go("checkout" if buy else "cart")


def wish(pid):
    if pid not in S.wish:
        S.wish.append(pid)
    go("wishlist")


def card(p, ctx):
    with st.container(border=True):
        st.markdown(f"<div style='font-size:60px;text-align:center'>{p['icon']}</div>", unsafe_allow_html=True)
        st.markdown(f"**{p['name']}**")
        st.caption(f"{'★' * int(p['rating'])} {p['rating']}")
        st.markdown(f"### {inr(p['price'])}")
        st.caption(f"M.R.P. ~~{inr(p['mrp'])}~~" + (f" · {p['off']}% off" if p["off"] else ""))
        a, b = st.columns(2)
        a.button("View", key=f"v{ctx}{p['id']}", on_click=go, args=("product",), kwargs=dict(pid=p["id"]))
        b.button("Add", key=f"a{ctx}{p['id']}", on_click=add, args=(p["id"],))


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


# ---------------- header ----------------
st.markdown("# shop**zon**.in 🛒")
with st.form("search", border=False):
    c1, c2, c3 = st.columns([2, 7, 1])
    cat = c1.selectbox("Category", [""] + list(CATEGORIES), format_func=lambda k: CATEGORIES[k][0] if k else "All", label_visibility="collapsed")
    q = c2.text_input("Search", placeholder="Search Samsung S24 Ultra, iPhone, laptops...", label_visibility="collapsed")
    if c3.form_submit_button("🔍 Search"):
        go("search", q=q, cat=cat)
        st.rerun()
nav = [("Home", "home"), ("Today's Deals", "deals"), ("Best Sellers", "best"), (f"Cart ({sum(S.cart.values())})", "cart"),
       (f"Wish List ({len(S.wish)})", "wishlist"), ("Orders", "orders"), ("Sign in", "signin"), ("Help", "help")]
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
    st.info("Everything electronic, one search away: phones, laptops, earphones, tablets, TVs and more.")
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
    with c.container(border=True):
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
            st.radio("Payment", ["Cash on delivery", "UPI", "Credit/Debit card"])
            st.markdown(f"**Order total: {inr(t)}** (delivery FREE)")
            if st.form_submit_button("Place your order", type="primary"):
                if name and addr and city and len(pin) == 6 and pin.isdigit():
                    o = dict(id=f"D{random.randint(100, 999)}-{random.randint(1000000, 9999999)}", total=t,
                             items=[f"{n} × {BY_ID[i]['name']}" for i, n in S.cart.items()])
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
