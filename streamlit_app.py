"""Shopzon: Amazon-style demo store in Streamlit. Run: streamlit run streamlit_app.py"""
import base64
import random
from datetime import datetime, timedelta, timezone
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
.pimg{padding:0!important;overflow:hidden}
.ptitle{font-size:24px;font-weight:600;line-height:1.3;margin-bottom:6px}
.badge{display:inline-block;background:#067d62;color:#fff;font-size:12px;padding:2px 8px;border-radius:4px;margin:6px 0}
.offer{border:1px solid #e5e7eb;border-radius:10px;padding:10px;font-size:12.5px;line-height:1.4;min-height:130px}
.offer b{display:block;margin-bottom:4px;font-size:13.5px}
.feat{text-align:center;font-size:12.5px;padding:8px 2px;color:#374151}
.spec{width:100%;border-collapse:collapse;font-size:14px}
.spec th{width:34%;text-align:left;background:#f9fafb;padding:8px 12px;border:1px solid #e5e7eb;font-weight:500}
.spec td{padding:8px 12px;border:1px solid #e5e7eb}
.bar{display:flex;gap:10px;align-items:center;font-size:13px;margin:5px 0}.bar span:first-child{width:48px}.bar span:last-child{width:36px;text-align:right}
.bar i{flex:1;height:14px;background:#f1f3f4;border-radius:7px;overflow:hidden}.bar u{display:block;height:100%;background:#ff9900;text-decoration:none}
[data-testid="stToastContainer"]{top:16px!important;bottom:auto!important;right:16px!important;left:auto!important;align-items:flex-end}
[data-testid="stToast"]{background:#fff;border:1px solid #e5e7eb;border-left:4px solid #067d62;border-radius:6px;box-shadow:0 6px 20px rgba(0,0,0,.15);min-width:280px;max-width:380px}
[data-testid="stToast"] *{color:#111}
[class*="st-key-name_"] button{background:transparent!important;border:0!important;box-shadow:none!important;padding:0!important;min-height:0!important;height:auto!important;justify-content:flex-start!important;text-align:left!important;border-radius:0!important}
[class*="st-key-name_"] button p{color:#007185!important;font-size:14.5px;font-weight:500;line-height:1.35;white-space:normal;text-align:left}
[class*="st-key-name_"] button:hover p{color:#c7511f!important;text-decoration:underline}
.bank{display:flex;gap:10px;align-items:flex-start;border:1px solid #e5e7eb;border-radius:10px;padding:9px 12px;margin:6px 0;font-size:13px;line-height:1.4}
.bank i{font-style:normal;background:#eef6ff;color:#0b5394;font-weight:700;border-radius:6px;padding:3px 8px;white-space:nowrap;font-size:12px}
.emi{width:100%;border-collapse:collapse;font-size:13px}.emi th,.emi td{border:1px solid #e5e7eb;padding:6px 10px;text-align:left}.emi th{background:#f9fafb;font-weight:500}
.deliv{font-size:14px;line-height:1.6}.deliv b.g{color:#067d62}
.rev{border-top:1px solid #e5e7eb;padding:10px 0;font-size:14px}.rev .who{font-weight:600}.rev .vp{color:#c45500;font-size:12px}
</style>""", unsafe_allow_html=True)

CATEGORIES = {"smartphones": ("Smartphones", "📱"), "tablets": ("Tablets", "📲"),
              "laptops": ("Laptops", "💻"), "watches": ("Smartwatches", "⌚")}
KIND = {"smartphones": "phone", "tablets": "tablet", "laptops": "laptop", "watches": "watch"}
# name, brand, category, price (INR), MRP, rating, ratings count, colours, highlights, specs, warranty.  SAMPLE data: edit freely
RAW = [
    ("Apple iPhone 15 (128 GB)", "Apple", "smartphones", 66900, 79900, 4.6, 12480,
     [("Black", "#2b2b2e"), ("Blue", "#b9cfe3"), ("Pink", "#f1d4d8"), ("Yellow", "#efe3a9")],
     ["6.1-inch Super Retina XDR display with Dynamic Island", "48 MP Main camera with 2x Telephoto", "A16 Bionic chip for fast, smooth performance", "USB-C connector and all-day battery life"],
     [("Display", "6.1-inch Super Retina XDR OLED"), ("Processor", "A16 Bionic"), ("RAM / Storage", "6 GB / 128 GB"), ("Rear camera", "48 MP + 12 MP"),
      ("Front camera", "12 MP TrueDepth"), ("Battery", "Up to 20 hrs video playback"), ("OS", "iOS 17"), ("Connectivity", "5G, Wi-Fi 6, Bluetooth 5.3")], "1 year warranty"),
    ("Apple iPhone 15 Pro Max (256 GB)", "Apple", "smartphones", 148900, 159900, 4.6, 6120,
     [("Natural Titanium", "#a9a49c"), ("Blue Titanium", "#3b4655"), ("White Titanium", "#e5e4df"), ("Black Titanium", "#2f3033")],
     ["Titanium design, the lightest Pro Max yet", "48 MP Main camera with 5x Telephoto", "A17 Pro chip with a 6-core GPU", "Action button and USB-C with USB 3 speeds"],
     [("Display", "6.7-inch Super Retina XDR OLED, 120 Hz"), ("Processor", "A17 Pro"), ("RAM / Storage", "8 GB / 256 GB"), ("Rear camera", "48 MP + 12 MP + 12 MP"),
      ("Front camera", "12 MP TrueDepth"), ("Battery", "Up to 29 hrs video playback"), ("OS", "iOS 17"), ("Connectivity", "5G, Wi-Fi 6E, Bluetooth 5.3")], "1 year warranty"),
    ("Samsung Galaxy M35 5G (6 GB / 128 GB)", "Samsung", "smartphones", 16999, 24999, 4.1, 8934,
     [("Moonlight Blue", "#5b7fa8"), ("Daybreak Blue", "#9bb8d6"), ("Thunder Grey", "#55585d")],
     ["6.6-inch FHD+ Super AMOLED, 120 Hz display", "50 MP triple camera with OIS", "6000 mAh battery with 25W fast charging", "4 generations of OS upgrades"],
     [("Display", "6.6-inch Super AMOLED, 120 Hz"), ("Processor", "Exynos 1380"), ("RAM / Storage", "6 GB / 128 GB"), ("Rear camera", "50 MP + 8 MP + 2 MP"),
      ("Front camera", "13 MP"), ("Battery", "6000 mAh, 25W charging"), ("OS", "Android 14, One UI 6.1"), ("Connectivity", "5G, Wi-Fi 5, Bluetooth 5.3")], "1 year warranty"),
    ("Redmi Note 13 Pro+ 5G (8 GB / 256 GB)", "Xiaomi", "smartphones", 27999, 33999, 4.2, 21540,
     [("Fusion Purple", "#8e72b4"), ("Fusion Black", "#25262a"), ("Fusion White", "#ececec")],
     ["200 MP OIS camera for sharp low-light photos", "6.67-inch 1.5K curved AMOLED, 120 Hz", "120W HyperCharge: 0 to 100% in about 19 minutes", "IP68 dust and water resistance"],
     [("Display", "6.67-inch 1.5K AMOLED, 120 Hz"), ("Processor", "MediaTek Dimensity 7200 Ultra"), ("RAM / Storage", "8 GB / 256 GB"), ("Rear camera", "200 MP + 8 MP + 2 MP"),
      ("Front camera", "16 MP"), ("Battery", "5000 mAh, 120W charging"), ("OS", "Android 13, HyperOS"), ("Connectivity", "5G, Wi-Fi 6, Bluetooth 5.2")], "1 year warranty"),
    ("Apple iPad (10th Generation) 64 GB Wi-Fi", "Apple", "tablets", 33900, 39900, 4.6, 5210,
     [("Blue", "#8fb3d9"), ("Pink", "#f0b9c8"), ("Yellow", "#f2dc8a"), ("Silver", "#d9dadb")],
     ["10.9-inch Liquid Retina display", "A14 Bionic chip with 6-core CPU", "12 MP Ultra Wide front camera in landscape", "USB-C, Wi-Fi 6 and all-day battery life"],
     [("Display", "10.9-inch Liquid Retina, 2360 x 1640"), ("Processor", "A14 Bionic"), ("Storage", "64 GB"), ("Rear camera", "12 MP"),
      ("Front camera", "12 MP Ultra Wide"), ("Battery", "Up to 10 hrs"), ("OS", "iPadOS 17"), ("Connectivity", "Wi-Fi 6, Bluetooth 5.2")], "1 year warranty"),
    ("Samsung Galaxy Tab S9 FE (6 GB / 128 GB)", "Samsung", "tablets", 29999, 44999, 4.3, 2870,
     [("Gray", "#7b7f86"), ("Mint", "#b5d8c8"), ("Lavender", "#cdbfe3")],
     ["10.9-inch display with 90 Hz refresh rate", "S Pen included in the box", "IP68 water and dust resistant", "8000 mAh battery with 45W fast charging"],
     [("Display", "10.9-inch TFT, 2304 x 1440, 90 Hz"), ("Processor", "Exynos 1380"), ("RAM / Storage", "6 GB / 128 GB"), ("Rear camera", "8 MP"),
      ("Front camera", "12 MP Ultra Wide"), ("Battery", "8000 mAh, 45W charging"), ("OS", "Android 13, One UI 5.1"), ("Connectivity", "Wi-Fi 6, Bluetooth 5.3")], "1 year warranty"),
    ("Apple MacBook Air 13-inch M2 (8 GB / 256 GB)", "Apple", "laptops", 89900, 114900, 4.7, 3945,
     [("Midnight", "#2e3642"), ("Starlight", "#e8e1d3"), ("Space Grey", "#7d7e80"), ("Silver", "#d9dadb")],
     ["13.6-inch Liquid Retina display with 500 nits brightness", "Apple M2 chip with 8-core CPU and 8-core GPU", "Up to 18 hours of battery life, fanless silent design", "1080p FaceTime HD camera, MagSafe charging"],
     [("Display", "13.6-inch Liquid Retina, 2560 x 1664"), ("Processor", "Apple M2, 8-core"), ("Memory", "8 GB unified"), ("Storage", "256 GB SSD"),
      ("Weight", "1.24 kg"), ("Battery", "Up to 18 hrs"), ("OS", "macOS"), ("Ports", "2 x Thunderbolt, MagSafe 3, headphone jack")], "1 year warranty"),
    ("ASUS Vivobook 15 (Ryzen 5 7520U, 16 GB / 512 GB)", "ASUS", "laptops", 42990, 61990, 4.2, 1760,
     [("Quiet Blue", "#4a5d7e"), ("Cool Silver", "#c9ccd1")],
     ["15.6-inch FHD anti-glare display", "AMD Ryzen 5 7520U with 16 GB LPDDR5 RAM", "512 GB NVMe SSD for fast boot and loading", "Windows 11 Home with Microsoft Office Home 2021"],
     [("Display", "15.6-inch FHD, 1920 x 1080"), ("Processor", "AMD Ryzen 5 7520U"), ("Memory", "16 GB LPDDR5"), ("Storage", "512 GB SSD"),
      ("Weight", "1.7 kg"), ("Battery", "42 Wh, up to 8 hrs"), ("OS", "Windows 11 Home"), ("Ports", "USB-C, 2 x USB-A, HDMI, headphone jack")], "1 year warranty"),
    ("Apple Watch Series 9 (GPS, 45 mm)", "Apple", "watches", 41900, 44900, 4.6, 4120,
     [("Midnight", "#26292e"), ("Starlight", "#e9e2d2"), ("Pink", "#e8c4c8"), ("Red", "#b3202a")],
     ["Always-On Retina display up to 2000 nits bright", "S9 chip with Double Tap gesture", "ECG, temperature sensing and Crash Detection", "Water resistant up to 50 metres"],
     [("Display", "45 mm Always-On Retina LTPO OLED"), ("Chip", "S9 SiP"), ("Case", "Aluminium"), ("Sensors", "ECG, heart rate, temperature, accelerometer"),
      ("Battery", "Up to 18 hrs"), ("Water resistance", "50 metres"), ("Compatibility", "iPhone XS or later"), ("Connectivity", "Bluetooth 5.3, Wi-Fi")], "1 year warranty"),
    ("Samsung Galaxy Watch6 (44 mm, Bluetooth)", "Samsung", "watches", 22999, 36999, 4.2, 2330,
     [("Graphite", "#3c3e42"), ("Silver", "#cfd1d4"), ("Gold", "#d9c19a")],
     ["1.5-inch Super AMOLED display with sapphire crystal glass", "Body composition, ECG and sleep coaching", "Up to 40 hours of battery life", "Works with Android phones"],
     [("Display", "1.5-inch Super AMOLED"), ("Chip", "Exynos W930"), ("Memory", "2 GB RAM / 16 GB storage"), ("Sensors", "BioActive: heart rate, ECG, BIA"),
      ("Battery", "425 mAh, up to 40 hrs"), ("Water resistance", "5 ATM + IP68"), ("Compatibility", "Android 10 or later"), ("Connectivity", "Bluetooth 5.3, Wi-Fi")], "1 year warranty"),
]
PRODUCTS = [dict(id=i + 1, name=n, brand=b, cat=c, price=p, mrp=m, rating=r, reviews=rv, colors=cl, bullets=hl, specs=sp, warranty=w,
                 kind=KIND[c], icon=CATEGORIES[c][1], off=round((1 - p / m) * 100))
            for i, (n, b, c, p, m, r, rv, cl, hl, sp, w) in enumerate(RAW)]
BY_ID = {p["id"]: p for p in PRODUCTS}
IST = timezone(timedelta(hours=5, minutes=30))


def eta(days):
    d = datetime.now(IST) + timedelta(days=days)
    return f"{d:%A}, {d.day} {d:%B}"


def offers(p):
    pr = p["price"]
    return [("Bank Offer", f"Flat 10% instant discount up to {inr(min(1500, pr // 10))} on select credit cards. Min. purchase {inr(5000)}."),
            ("No Cost EMI", f"No Cost EMI from {inr(pr // 6)}/month for 6 months on select cards."),
            ("Cashback", f"Get {inr(min(500, pr // 50))} cashback on your first UPI payment."),
            ("Exchange", f"Up to {inr(min(30000, pr * 35 // 100))} off on exchange of your old device.")]


def bank_offers(p):
    pr = p["price"]
    return [("HDFC Bank", f"10% instant discount up to {inr(min(2000, pr // 10))} on HDFC Bank Credit Card and EMI transactions. Min. order value {inr(10000)}."),
            ("ICICI Bank", f"5% cashback up to {inr(min(1000, pr // 20))} on ICICI Bank Credit Cards (non-EMI). Valid once per card."),
            ("SBI Card", f"7.5% instant discount up to {inr(min(1500, pr * 3 // 40))} on SBI Credit Card EMI. Min. order value {inr(15000)}."),
            ("Axis Bank", f"Flat {inr(min(750, pr // 40))} off on Axis Bank Debit and Credit Cards. Min. order value {inr(5000)}."),
            ("Partner offer", "Get GST invoice and save up to 28% on business purchases.")]


def emi_rows(p):
    pr = p["price"]
    return [(f"{m} months", inr(pr // m), "No Cost EMI" if m <= 6 else f"{inr(round(pr * (1 + 0.145 * m / 12)) // m)} (14.5% p.a.)") for m in (3, 6, 9, 12)]


def delivery_days(pin):
    """Sample logic: PINs starting with 5 (Andhra/Telangana) get faster delivery."""
    if len(pin) == 6 and pin.isdigit():
        return 2 if pin[0] == "5" else 3 + int(pin[0]) % 3
    return 3


def sample_reviews(p):
    rnd = random.Random(p["id"])
    pool = [("Ravi K.", 5, "Worth every rupee", "Excellent build quality and the performance is smooth. Delivery was on time."),
            ("Sneha M.", 4, "Very good, minor issues", "Display and camera are great. Battery could be a little better but overall happy."),
            ("Arjun P.", 5, "Value for money", "Packaging was perfect and the product matches the description exactly."),
            ("Divya S.", 4, "Good purchase", "Using it for a few weeks now. Fast, reliable and looks premium."),
            ("Imran A.", 5, "Highly recommended", "Bought during the sale with the bank offer. Great deal, genuine product.")]
    return rnd.sample(pool, 3)


def art(kind, view, c):
    """Draws a simple device illustration as SVG. view 0 = front, 1 = back, 2 = both."""
    R = lambda x, y, w, h, r, f, s="none": f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}"/>'
    C = lambda x, y, r, f: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"/>'
    D, G = "#1f2328", "url(#g)"

    def dev(back):
        if kind in ("phone", "tablet"):
            w, h = (130, 270) if kind == "phone" else (250, 330)
            x, y = 200 - w // 2, 200 - h // 2
            if not back:
                return R(x, y, w, h, 22, D) + R(x + 8, y + 8, w - 16, h - 16, 16, G) + (C(200, y + 18, 4, "#000") if kind == "phone" else "")
            cam = (C(x + 30, y + 32, 14, D) + C(x + 30, y + 68, 14, D) + C(x + 66, y + 50, 14, D)) if kind == "phone" else (C(x + 30, y + 30, 14, D) + C(x + 30, y + 66, 14, D))
            return R(x, y, w, h, 22, c, "#0002") + cam + C(200, y + h // 2, 12, "#ffffff66")
        if kind == "laptop":
            if not back:
                return R(70, 90, 260, 170, 12, D) + R(80, 100, 240, 150, 6, G) + f'<path d="M40 262H360L345 292H55Z" fill="{c}" stroke="#0002"/>' + R(170, 262, 60, 6, 3, "#0003")
            return R(60, 120, 280, 160, 12, c, "#0002") + C(200, 200, 14, "#ffffff66") + R(50, 280, 300, 8, 4, "#9ca3af")
        strap = R(165, 30, 70, 340, 30, c, "#0002")
        if not back:
            return strap + R(130, 130, 140, 140, 36, D) + R(140, 140, 120, 120, 28, G) + '<text x="200" y="212" text-anchor="middle" fill="#fff" font-size="30" font-family="Arial">10:09</text>'
        return strap + R(130, 130, 140, 140, 36, "#d1d5db") + C(200, 200, 42, "#6b7280") + C(200, 200, 22, "#374151")

    body = dev(view == 1) if view < 2 else f'<g transform="translate(0,80) scale(.6)">{dev(False)}</g><g transform="translate(160,80) scale(.6)">{dev(True)}</g>'
    defs = '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1e3a8a"/><stop offset="1" stop-color="#7c3aed"/></linearGradient></defs>'
    return f'<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg"><rect width="400" height="400" fill="#f9fafb"/>{defs}{body}</svg>'


def pic(kind, view, c, h=170):
    b = base64.b64encode(art(kind, view, c).encode()).decode()
    return f'<img src="data:image/svg+xml;base64,{b}" style="width:100%;height:{h}px;object-fit:contain;display:block;border-radius:10px;background:#f9fafb">'


S = st.session_state
for k, v in dict(page="home", q="", cat="", pid=1, cart={}, wish=[], orders=[], done=None, toast=None, view=0).items():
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
    safe = "".join(c for c in ctx if c.isalnum())
    with st.container(key="card_" + safe + str(p["id"])):
        full = int(p["rating"])
        st.markdown(f"<div class='pimg'>{pic(p['kind'], 0, p['colors'][0][1], 170)}</div>", unsafe_allow_html=True)
        # clicking the model name opens the product page (like Amazon)
        st.button(p["name"], key=f"name_{safe}_{p['id']}", on_click=go, args=("product",), kwargs=dict(pid=p["id"], view=0))
        st.markdown(
            f"<div class='stars'>{'★' * full}<span>{'★' * (5 - full)}</span> <b>{p['rating']}</b> <span style='color:#6b7280'>({p['reviews']:,})</span></div>"
            f"<div class='price'>{inr(p['price'])}</div><div class='sub'>M.R.P.: <span class='mrp'>{inr(p['mrp'])}</span>"
            + (f" <span class='off'>({p['off']}% off)</span>" if p["off"] else "") + "</div>"
            + f"<div class='sub'>FREE delivery <b>{eta(3)}</b></div>", unsafe_allow_html=True)
        a, b = st.columns(2)
        a.button("View", key=f"v{safe}{p['id']}", on_click=go, args=("product",), kwargs=dict(pid=p["id"], view=0), use_container_width=True)
        b.button("Add", key=f"a{safe}{p['id']}", on_click=add, args=(p["id"],), use_container_width=True)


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
    q = c2.text_input("Search", placeholder="Search iPhone 15, MacBook, Galaxy Watch...", label_visibility="collapsed")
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
    st.markdown("<div class='hero'><div class='ht'>Everything electronic, one search away</div><div class='hp'>Phones, tablets, laptops and smartwatches.</div></div>", unsafe_allow_html=True)
    st.subheader("Featured products")
    grid(PRODUCTS, "h1", 5)
elif pg == "search":
    title = f'Results for "{S.q}"' if S.q else (CATEGORIES[S.cat][0] if S.cat else "All products")
    listing(search(S.q, S.cat), title)
elif pg == "deals":
    listing(sorted(PRODUCTS, key=lambda p: -p["off"]), "Today's Deals")
elif pg == "best":
    listing(sorted(PRODUCTS, key=lambda p: -p["rating"]), "Best Sellers")
elif pg == "product":
    p = BY_ID[S.pid]
    cname = S.get(f"col{p['id']}", p["colors"][0][0])
    chex = dict(p["colors"]).get(cname, p["colors"][0][1])
    cl, cm, cr = st.columns([4, 5, 3], gap="large")
    with cl:
        tcol, mcol = st.columns([1, 5])
        with tcol:  # 3 clickable thumbnails, like the Amazon image strip
            for i in range(3):
                bd = "2px solid #ff9900" if S.view == i else "1px solid #e5e7eb"
                st.markdown(f"<div style='border:{bd};border-radius:8px;overflow:hidden'>{pic(p['kind'], i, chex, 56)}</div>", unsafe_allow_html=True)
                st.button(str(i + 1), key=f"th{i}", on_click=lambda i=i: S.update(view=i), use_container_width=True)
        with mcol:
            st.markdown(pic(p["kind"], S.view, chex, 420), unsafe_allow_html=True)
            st.caption(["Front view", "Back view", "Front and back"][S.view] + " · pick a colour to update the pictures")
    with cm:
        full = int(p["rating"])
        st.markdown(f"<div class='ptitle'>{p['name']}</div>"
                    f"<div class='stars'>{'★' * full}<span>{'★' * (5 - full)}</span> <b>{p['rating']}</b> · {p['reviews']:,} ratings · Brand: <b>{p['brand']}</b></div>"
                    + ("<div class='badge'>Best Seller</div>" if p["rating"] >= 4.5 else "")
                    + f"<hr><div><span class='off'>-{p['off']}%</span> <span class='price' style='font-size:30px'>{inr(p['price'])}</span></div>"
                    f"<div class='sub'>M.R.P.: <span class='mrp'>{inr(p['mrp'])}</span> · Inclusive of all taxes</div>", unsafe_allow_html=True)
        st.markdown("**Offers** <span class='sub'>(sample offers for this demo)</span>", unsafe_allow_html=True)
        for col, (t, x) in zip(st.columns(4), offers(p)):
            col.markdown(f"<div class='offer'><b>{t}</b>{x}</div>", unsafe_allow_html=True)
        for col, t in zip(st.columns(4), ["🚚 Free delivery", "↩️ 7-day replacement", f"🛡️ {p['warranty']}", "💵 Pay on delivery"]):
            col.markdown(f"<div class='feat'>{t}</div>", unsafe_allow_html=True)
        st.markdown("**Credit card & bank offers**")
        st.markdown("".join(f"<div class='bank'><i>{b_}</i><span>{t_}</span></div>" for b_, t_ in bank_offers(p)), unsafe_allow_html=True)
        with st.expander("EMI options"):
            st.markdown("<table class='emi'><tr><th>Tenure</th><th>Monthly instalment</th><th>Interest</th></tr>"
                        + "".join(f"<tr><td>{a_}</td><td>{b_}</td><td>{c_}</td></tr>" for a_, b_, c_ in emi_rows(p)) + "</table>", unsafe_allow_html=True)
        st.radio("Colour", [n for n, _ in p["colors"]], key=f"col{p['id']}", horizontal=True)
        st.markdown("**About this item**\n" + "\n".join(f"- {b}" for b in p["bullets"]))
    with cr.container(key="buybox"):
        n = datetime.now(IST); left = 1439 - (n.hour * 60 + n.minute)
        dd = delivery_days(S.get("pin", ""))
        st.markdown(f"<div class='price'>{inr(p['price'])}</div><div class='sub'><span class='mrp'>{inr(p['mrp'])}</span></div>"
                    f"<div style='font-size:14px;line-height:1.5'><b>FREE delivery</b> <b>{eta(dd)}</b>.<br>Fastest delivery <b>{eta(max(1, dd - 1))}</b>. "
                    f"Order within <span style='color:#067d62'>{left // 60} hrs {left % 60} mins</span>.</div>", unsafe_allow_html=True)
        pin = st.text_input("Delivery PIN code", key="pin", placeholder="e.g. 520001")
        st.caption(f"📍 Delivering to {pin}: estimated by {eta(dd)}" if len(pin) == 6 and pin.isdigit() else "Enter your PIN code to confirm delivery date")
        st.markdown("<span style='color:#067d62;font-size:18px'>In stock</span>", unsafe_allow_html=True)
        qty = st.selectbox("Quantity", range(1, 11), key="qty")
        st.button("Add to Cart", on_click=add, args=(p["id"], qty), use_container_width=True)
        st.button("Buy Now", type="primary", on_click=add, args=(p["id"], qty, True), use_container_width=True)
        st.button("♡ Add to Wish List", on_click=wish, args=(p["id"],), use_container_width=True)
        st.caption("Ships from and sold by Shopzon Retail · Secure transaction")
    st.divider()
    a, b = st.columns([3, 2], gap="large")
    with a:
        st.subheader("Product information")
        rows = p["specs"] + [("Brand", p["brand"]), ("Warranty", p["warranty"])]
        st.markdown("<table class='spec'>" + "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows) + "</table>", unsafe_allow_html=True)
    with b:
        st.subheader("Customer reviews")
        r = p["rating"]; d5 = min(78, int(40 + (r - 3.5) * 35)); d4 = max(12, int(34 - (r - 3.5) * 20))
        dist = [d5, d4, 6, 3, 100 - d5 - d4 - 9]
        st.markdown(f"<div class='price'>{r} out of 5</div><div class='sub'>{p['reviews']:,} global ratings</div>"
                    + "".join(f"<div class='bar'><span>{5 - i} star</span><i><u style='width:{v}%'></u></i><span>{v}%</span></div>" for i, v in enumerate(dist)), unsafe_allow_html=True)
    d1, d2 = st.columns(2, gap="large")
    with d1:
        st.subheader("Delivery & returns")
        st.markdown(f"<div class='deliv'>🚚 <b class='g'>FREE delivery</b> by <b>{eta(dd)}</b><br>⚡ Fastest delivery by <b>{eta(max(1, dd - 1))}</b><br>"
                    f"↩️ 7-day replacement if the item is defective<br>🛡️ {p['warranty']} by the manufacturer<br>💵 Pay on Delivery available<br>"
                    "🔒 Secure transaction · Ships from and sold by Shopzon Retail</div>", unsafe_allow_html=True)
    with d2:
        st.subheader("Top reviews")
        st.markdown("".join(f"<div class='rev'><div class='who'>{w_}</div><div class='stars'>{'★' * r_}<span>{'★' * (5 - r_)}</span> <b>{t_}</b></div>"
                            f"<div class='vp'>Verified Purchase</div>{x_}</div>" for w_, r_, t_, x_ in sample_reviews(p)), unsafe_allow_html=True)
    st.subheader("Customers also viewed")
    grid(sorted([x for x in PRODUCTS if x["id"] != p["id"]], key=lambda x: x["cat"] != p["cat"])[:4], "rel")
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
