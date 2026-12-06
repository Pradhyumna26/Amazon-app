"""
Amazon-style demo storefront (Flask).  Run:  pip install flask  &&  python shop_app.py
Open http://127.0.0.1:5000

Pages: Home, Category, Search, Product, Sign-in (page only, no database), Account.
Prices are SAMPLE data in INR, roughly based on typical Indian listings; edit PRODUCTS to change them.
"""
import random
from flask import Flask, render_template_string, request, abort, session, redirect
from jinja2 import DictLoader

app = Flask(__name__)
app.secret_key = "demo-secret-change-me"

CATEGORIES = {
    "smartphones": ("Smartphones", "📱"), "earphones": ("Earphones & Headphones", "🎧"),
    "tablets": ("Tablets", "📲"), "laptops": ("Laptops", "💻"),
    "computers": ("Desktops & Monitors", "🖥️"), "tvs": ("Televisions", "📺"),
    "watches": ("Smartwatches", "⌚"), "accessories": ("Accessories", "🔌"),
    "cameras": ("Cameras", "📷"), "gaming": ("Gaming", "🎮"),
}

# (name, brand, category, price, mrp, rating)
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


def search(q="", cat="", sort=""):
    toks = q.lower().split()
    out = [p for p in PRODUCTS
           if (not cat or p["cat"] == cat)
           and all(t in f'{p["name"]} {p["brand"]} {CATEGORIES[p["cat"]][0]}'.lower() for t in toks)]
    key = {"low": lambda p: p["price"], "high": lambda p: -p["price"],
           "rating": lambda p: -p["rating"]}.get(sort)
    return sorted(out, key=key) if key else out


@app.template_filter("inr")
def inr(v):
    s = str(int(v))
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:]); head = head[:-2]
        s = ",".join(([head] if head else []) + parts + [tail])
    return "₹" + s


BASE = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{% block title %}Shopzon{% endblock %}</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:Arial,Helvetica,sans-serif;background:#eaeded;color:#0f1111}
a{color:inherit;text-decoration:none}a:hover{color:#c7511f}
.top{background:#131921;color:#fff;display:flex;align-items:center;gap:14px;padding:8px 16px;flex-wrap:wrap}
.logo{font-size:24px;font-weight:700}.logo span{color:#ff9900}
.srch{flex:1;display:flex;min-width:240px}
.srch select{border:0;background:#e6e6e6;border-radius:4px 0 0 4px;padding:0 6px;max-width:130px}
.srch input{flex:1;border:0;padding:11px;font-size:15px}
.srch button{border:0;background:#febd69;padding:0 18px;border-radius:0 4px 4px 0;font-size:16px;cursor:pointer}
.top a{color:#fff}.top small{display:block;font-size:11px;color:#ccc}
.nav{background:#232f3e;color:#fff;padding:8px 16px;display:flex;gap:18px;overflow-x:auto;white-space:nowrap;font-size:14px}
.nav a:hover{color:#febd69}
.wrap{max-width:1400px;margin:0 auto;padding:16px}
.hero{background:linear-gradient(135deg,#232f3e,#37475a);color:#fff;border-radius:6px;padding:48px 32px;margin-bottom:16px}
.hero h1{margin:0 0 8px;font-size:34px}.hero p{margin:0 0 16px;color:#ddd}
.btn{display:inline-block;background:#ffd814;border:1px solid #fcd200;border-radius:20px;padding:9px 20px;cursor:pointer;color:#0f1111;font-size:14px}
.btn:hover{background:#f7ca00;color:#0f1111}.btn.o{background:#ffa41c;border-color:#ff8f00}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:16px}
.card{background:#fff;padding:16px;border-radius:4px}
.card h3{margin:0 0 10px;font-size:19px}
.pc{display:flex;flex-direction:column;gap:6px}
.pc .img{font-size:70px;text-align:center;background:#f7f7f7;border-radius:4px;padding:18px}
.pc .t{font-size:14px;line-height:1.3;height:55px;overflow:hidden}
.pr{font-size:22px}.mrp{color:#565959;font-size:13px;text-decoration:line-through}.off{color:#cc0c39;font-size:13px}
.st{color:#f90;font-size:14px}.hdr{display:flex;justify-content:space-between;align-items:center;margin:4px 0 12px;flex-wrap:wrap;gap:8px}
.det{display:grid;grid-template-columns:1fr 1.3fr 260px;gap:24px;background:#fff;padding:24px;border-radius:4px}
.det .img{font-size:160px;text-align:center;background:#f7f7f7;border-radius:6px;padding:30px}
.buy{border:1px solid #d5d9d9;border-radius:8px;padding:16px;align-self:start;display:flex;flex-direction:column;gap:10px}
.sign{max-width:350px;margin:24px auto;background:#fff;border:1px solid #ddd;border-radius:8px;padding:22px}
.sign h1{font-size:28px;font-weight:400;margin:0 0 14px}.sign label{font-weight:700;font-size:13px}
.sign input{width:100%;padding:8px;margin:4px 0 14px;border:1px solid #a6a6a6;border-radius:3px}
.sign .btn{width:100%;text-align:center}.msg{background:#fef8e8;border:1px solid #f0c14b;padding:10px;font-size:13px;margin-bottom:12px;border-radius:4px}
.row{display:flex;gap:16px;padding:14px 0;border-bottom:1px solid #ddd}.ci{font-size:48px}
.dd{position:relative}.dd .menu{display:none;position:absolute;right:0;top:100%;background:#fff;width:250px;padding:14px;border-radius:4px;z-index:9;box-shadow:0 2px 8px #0005}
.dd:hover .menu,.dd:focus-within .menu{display:block}.menu a{display:block;color:#0f1111;padding:3px 0;font-size:14px}
.layout{display:grid;grid-template-columns:210px 1fr;gap:16px}.side{background:#fff;padding:14px;border-radius:4px;font-size:14px;align-self:start}
.side label{display:block;margin:4px 0}.side input[type=number]{width:80px}.side hr{margin:12px 0}
.fcols{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:20px;text-align:left;max-width:900px;margin:0 auto 18px}
.fcols a{display:block;color:#ddd;padding:2px 0}.fcols b{color:#fff}
@media(max-width:800px){.layout{grid-template-columns:1fr}}
footer{background:#232f3e;color:#ddd;text-align:center;padding:24px;margin-top:24px;font-size:13px}
@media(max-width:800px){.det{grid-template-columns:1fr}.det .img{font-size:100px}}
</style></head><body>
<header class="top">
 <a class="logo" href="/">shop<span>zon</span>.in</a>
 <form class="srch" action="/search">
  <select name="cat"><option value="">All</option>
   {% for k,v in cats.items() %}<option value="{{k}}" {{'selected' if k==cat}}>{{v[0]}}</option>{% endfor %}</select>
  <input name="q" value="{{q or ''}}" placeholder="Search Samsung S24 Ultra, iPhone, laptops..." aria-label="Search" list="sg" autocomplete="off"><datalist id="sg">{% for p in all_products %}<option value="{{p.name}}">{% endfor %}</datalist>
  <button aria-label="Search">🔍</button>
 </form>
 <div class="dd"><a href="/signin"><small>Hello, sign in</small><b>Account &amp; Lists ▾</b></a><div class="menu">
  <a class="btn o" href="/signin" style="text-align:center">Sign in</a><small style="color:#555">New customer? <a href="/register" style="display:inline;color:#007185">Start here.</a></small><hr>
  <b>Your Account</b><a href="/account">Account</a><a href="/orders">Orders</a><a href="/wishlist">Wish List</a><a href="/help">Customer Service</a></div></div>
 <a href="/orders"><small>Returns</small><b>&amp; Orders</b></a>
 <a href="/wishlist"><small>Your</small><b>♡ List ({{wish_n}})</b></a>
 <a href="/cart"><b>🛒 Cart ({{cart_n}})</b></a>
</header>
<nav class="nav"><a href="/search"><b>☰ All</b></a><a href="/deals">Today's Deals</a><a href="/bestsellers">Best Sellers</a>
 {% for k,v in cats.items() %}<a href="/category/{{k}}">{{v[0]}}</a>{% endfor %}<a href="/help">Customer Service</a></nav>
<main class="wrap">{% block body %}{% endblock %}</main>
<footer><div class="fcols"><div><b>Shop</b><a href="/deals">Today's Deals</a><a href="/bestsellers">Best Sellers</a>{% for k,v in cats.items() %}{% if loop.index<5 %}<a href="/category/{{k}}">{{v[0]}}</a>{% endif %}{% endfor %}</div>
<div><b>Your account</b><a href="/signin">Sign in</a><a href="/register">Create account</a><a href="/orders">Your orders</a><a href="/wishlist">Wish list</a></div>
<div><b>Help</b><a href="/help">Customer service</a><a href="/help#returns">Returns</a><a href="/help#delivery">Delivery</a></div></div>
Demo storefront for learning purposes. Not affiliated with Amazon. Prices are sample data.</footer>
</body></html>"""

CARD = """{% macro card(p) %}<a class="card pc" href="/product/{{p.id}}">
<div class="img">{{p.icon}}</div><div class="t">{{p.name}}</div>
<div class="st">{{'★'*p.rating|round(0,'floor')|int}} <span style="color:#007185">{{p.rating}}</span></div>
<div><span class="pr">{{p.price|inr}}</span> <span class="mrp">{{p.mrp|inr}}</span></div>
{% if p.off %}<div class="off">{{p.off}}% off</div>{% endif %}</a>{% endmacro %}"""

HOME = """{% extends 'base' %}{% from 'card' import card %}{% block body %}
<div class="hero"><h1>Everything electronic, one search away</h1>
<p>Phones, laptops, earphones, tablets, TVs and more.</p><a class="btn o" href="/search">Browse all products</a></div>
<div class="grid">
{% for k,v in cats.items() %}<div class="card"><h3>{{v[0]}}</h3>
 <div style="font-size:60px;text-align:center;background:#f7f7f7;padding:14px;border-radius:4px">{{v[1]}}</div>
 <p><a style="color:#007185" href="/category/{{k}}">Shop {{v[0]|lower}}</a></p></div>{% endfor %}</div>
<div class="hdr"><h2>Top deals today</h2></div>
<div class="grid">{% for p in deals %}{{card(p)}}{% endfor %}</div>
<div class="hdr"><h2>Best sellers</h2><a href="/bestsellers" style="color:#007185">See more</a></div>
<div class="grid">{% for p in best %}{{card(p)}}{% endfor %}</div>
<div class="hdr"><h2>Shop by brand</h2></div>
<div class="grid">{% for b in brands %}<a class="card" href="/search?brand={{b}}" style="text-align:center">{{b}}</a>{% endfor %}</div>{% endblock %}"""

LIST = """{% extends 'base' %}{% from 'card' import card %}{% block body %}
<div class="hdr"><div>{% if q %}<b>{{items|length}} results for "{{q}}"</b>{% elif cat %}<b>{{cats[cat][0]}}</b> ({{items|length}} items){% else %}<b>{{title or 'All products'}}</b>{% endif %}</div>
<form>{% for k,v in request.args.items(multi=True) if k!='sort' %}<input type="hidden" name="{{k}}" value="{{v}}">{% endfor %}
Sort by <select name="sort" onchange="this.form.submit()">
{% for v,l in [('','Featured'),('low','Price: low to high'),('high','Price: high to low'),('rating','Avg. rating')] %}
<option value="{{v}}" {{'selected' if v==sort}}>{{l}}</option>{% endfor %}</select></form></div>
<div class="layout"><form class="side" method="get">
{% for k,v in request.args.items(multi=True) if k not in ['brand','min','max','rating','deals'] %}<input type="hidden" name="{{k}}" value="{{v}}">{% endfor %}
<b>Brand</b>{% for b in brands %}<label><input type="checkbox" name="brand" value="{{b}}" {{'checked' if b in request.args.getlist('brand')}}> {{b}}</label>{% endfor %}<hr>
<b>Price (₹)</b><br><input type="number" name="min" placeholder="Min" value="{{request.args.get('min','')}}"> <input type="number" name="max" placeholder="Max" value="{{request.args.get('max','')}}"><hr>
<b>Customer review</b><label><input type="radio" name="rating" value="4" {{'checked' if request.args.get('rating')=='4'}}> 4★ &amp; up</label>
<label><input type="radio" name="rating" value="" {{'checked' if not request.args.get('rating')}}> Any</label><hr>
<label><input type="checkbox" name="deals" value="1" {{'checked' if request.args.get('deals')}}> Deals (20%+ off)</label>
<button class="btn" style="margin-top:10px">Apply filters</button> <a href="?" style="font-size:12px">Clear</a></form>
<div>{% if items %}<div class="grid">{% for p in items %}{{card(p)}}{% endfor %}</div>
{% else %}<div class="card">No results for "{{q}}". Try a shorter search, like "samsung" or "laptop".</div>{% endif %}</div></div>{% endblock %}"""

PRODUCT = """{% extends 'base' %}{% block title %}{{p.name}}{% endblock %}{% block body %}
<div class="det"><div class="img">{{p.icon}}</div>
<div><h1 style="font-size:24px;margin:0 0 8px">{{p.name}}</h1>
 <div class="st">{{'★'*p.rating|round(0,'floor')|int}} {{p.rating}}</div><hr>
 <div class="off">-{{p.off}}%</div><div class="pr" style="font-size:32px">{{p.price|inr}}</div>
 <div class="mrp">M.R.P.: {{p.mrp|inr}}</div>
 <p>Brand: <b>{{p.brand}}</b><br>Category: <a style="color:#007185" href="/category/{{p.cat}}">{{cats[p.cat][0]}}</a></p></div>
<div class="buy"><span class="pr">{{p.price|inr}}</span><span style="color:#007600">In stock</span>
 <form method="post" action="/cart/add/{{p.id}}" style="display:flex;flex-direction:column;gap:8px">
 Qty <select name="qty">{% for n in range(1,11) %}<option>{{n}}</option>{% endfor %}</select>
 <button class="btn">Add to Cart</button><button class="btn o" name="buy" value="1">Buy Now</button></form>
 <form method="post" action="/wishlist/add/{{p.id}}"><button class="btn" style="background:#fff;border-color:#d5d9d9;width:100%">♡ Add to Wish List</button></form>
 <small>FREE delivery · 7-day returns · Pay on delivery</small></div></div>
{% if related %}<div class="hdr"><h2>Related items</h2></div>{% from 'card' import card %}
<div class="grid">{% for r in related %}{{card(r)}}{% endfor %}</div>{% endif %}{% endblock %}"""

SIGNIN = """{% extends 'base' %}{% block body %}<div class="sign"><h1>Sign in</h1>
{% if sent %}<div class="msg">Demo only: there is no database, so no one is signed in.</div>{% endif %}
<form method="post"><label for="e">Email or mobile phone number</label><input id="e" name="email">
<label for="p">Password</label><input id="p" name="password" type="password">
<button class="btn o">Sign in</button></form>
<p style="font-size:12px">New customer? <a style="color:#007185" href="/signin">Create your account</a></p></div>{% endblock %}"""

ACCOUNT = """{% extends 'base' %}{% block body %}<h1 style="font-weight:400">Your Account</h1><div class="grid">
{% for t,d in [('Your Orders','Track, return, or buy things again'),('Login & security','Edit login, name, and mobile number'),
('Your Addresses','Edit addresses for orders'),('Payment options','Edit or add payment methods'),
('Your Wishlist','View and manage saved items'),('Customer Service','Browse help topics')] %}
<a class="card" href="{{ {'Your Orders':'/orders','Your Wishlist':'/wishlist','Customer Service':'/help'}.get(t,'/signin') }}"><h3>{{t}}</h3><p>{{d}}</p></a>{% endfor %}</div>{% endblock %}"""

app.jinja_loader = DictLoader({"base": BASE, "card": CARD, "home": HOME, "list": LIST,
                               "product": PRODUCT, "signin": SIGNIN, "account": ACCOUNT})


def page(name, **kw):
    kw.setdefault("cats", CATEGORIES); kw.setdefault("q", ""); kw.setdefault("cat", "")
    return render_template_string(open_tpl(name), **kw)


def open_tpl(name):
    return "{% include '" + name + "' %}"


@app.route("/")
def home():
    return page("home", deals=sorted(PRODUCTS, key=lambda p: -p["off"])[:8],
                best=sorted(PRODUCTS, key=lambda p: -p["rating"])[:8])


@app.route("/search")
def search_page():
    q, cat, sort = request.args.get("q", "").strip(), request.args.get("cat", ""), request.args.get("sort", "")
    return page("list", items=refine(search(q, cat, sort)), q=q, cat=cat, sort=sort)


@app.route("/category/<slug>")
def category(slug):
    if slug not in CATEGORIES:
        abort(404)
    return page("list", items=refine(search(cat=slug, sort=request.args.get("sort", ""))), cat=slug,
                sort=request.args.get("sort", ""))


@app.route("/product/<int:pid>")
def product(pid):
    p = next((x for x in PRODUCTS if x["id"] == pid), None) or abort(404)
    rel = [x for x in PRODUCTS if x["cat"] == p["cat"] and x["id"] != pid][:4]
    return page("product", p=p, related=rel)


@app.route("/signin", methods=["GET", "POST"])
def signin():
    return page("signin", sent=request.method == "POST")


@app.route("/account")
def account():
    return page("account")



# ---------- Extra pages: filters, cart, checkout, wish list, orders, help ----------
BY_ID = {p["id"]: p for p in PRODUCTS}
BRANDS = sorted({p["brand"] for p in PRODUCTS})


@app.context_processor
def inject():
    return dict(cart_n=sum(session.get("cart", {}).values()), wish_n=len(session.get("wish", [])),
                all_products=PRODUCTS, brands=BRANDS)


def refine(items):
    a = request.args
    bs, lo, hi, r = a.getlist("brand"), a.get("min", type=int), a.get("max", type=int), a.get("rating", type=float)
    return [p for p in items if (not bs or p["brand"] in bs) and (lo is None or p["price"] >= lo)
            and (hi is None or p["price"] <= hi) and (not r or p["rating"] >= r)
            and (not a.get("deals") or p["off"] >= 20)]


def lines():
    return [dict(p=BY_ID[int(k)], qty=q) for k, q in session.get("cart", {}).items() if int(k) in BY_ID]


def total(ls):
    return sum(l["p"]["price"] * l["qty"] for l in ls)


CART = """{% extends 'base' %}{% block body %}<div class="card"><h1 style="font-weight:400">Shopping Cart</h1>
{% if ls %}{% for l in ls %}<div class="row"><div class="ci">{{l.p.icon}}</div><div style="flex:1"><a href="/product/{{l.p.id}}">{{l.p.name}}</a>
<div class="pr">{{l.p.price|inr}}</div><form method="post" action="/cart/update/{{l.p.id}}"><select name="qty" onchange="this.form.submit()">
{% for n in range(0,11) %}<option value="{{n}}" {{'selected' if n==l.qty}}>{{'Delete' if n==0 else n}}</option>{% endfor %}</select></form></div></div>{% endfor %}
<p style="text-align:right;font-size:18px">Subtotal ({{n}} items): <b>{{t|inr}}</b></p><a class="btn o" href="/checkout">Proceed to Buy</a>
{% else %}<p>Your cart is empty. <a style="color:#007185" href="/">Continue shopping</a></p>{% endif %}</div>{% endblock %}"""

CHECKOUT = """{% extends 'base' %}{% block body %}<div class="det" style="grid-template-columns:1fr 300px"><form method="post" class="sign" style="margin:0;max-width:none">
<h1>Checkout</h1><div class="msg">Demo only: nothing is charged.</div>
<label>Full name</label><input name="name" required><label>Address</label><input name="addr" required>
<label>City</label><input name="city" required><label>PIN code</label><input name="pin" required pattern="[0-9]{6}">
<label>Payment</label><label><input type="radio" name="pay" checked style="width:auto"> Cash on delivery</label>
<label><input type="radio" name="pay" style="width:auto"> UPI</label><label><input type="radio" name="pay" style="width:auto"> Credit/Debit card</label><br>
<button class="btn o">Place your order</button></form>
<div class="buy"><b>Order summary</b>{% for l in ls %}<div style="font-size:13px">{{l.qty}} × {{l.p.name}}</div>{% endfor %}
<hr>Delivery: FREE<br><b style="font-size:20px">Order total: {{t|inr}}</b></div></div>{% endblock %}"""

DONE = """{% extends 'base' %}{% block body %}<div class="card"><h1 style="font-weight:400">✅ Order placed</h1>
<p>Thank you, {{who}}. Order <b>{{oid}}</b> for <b>{{t|inr}}</b> will arrive in 2-3 days.</p>
<a class="btn" href="/orders">View your orders</a></div>{% endblock %}"""

ORDERS = """{% extends 'base' %}{% block body %}<div class="card"><h1 style="font-weight:400">Your Orders</h1>
{% for o in orders|reverse %}<div class="row"><div style="flex:1"><b>{{o.id}}</b> · {{o.total|inr}}<br><small>{{o['items']|join(', ')}}</small></div><span style="color:#007600">Confirmed</span></div>
{% else %}<p>No orders yet. <a style="color:#007185" href="/">Start shopping</a></p>{% endfor %}</div>{% endblock %}"""

WISH = """{% extends 'base' %}{% from 'card' import card %}{% block body %}<div class="hdr"><h1 style="font-weight:400">Your Wish List</h1></div>
{% if items %}<div class="grid">{% for p in items %}<div>{{card(p)}}<form method="post" action="/wishlist/remove/{{p.id}}"><button class="btn" style="width:100%;margin-top:4px">Remove</button></form></div>{% endfor %}</div>
{% else %}<div class="card">Your list is empty. Use "Add to Wish List" on any product.</div>{% endif %}{% endblock %}"""

HELP = """{% extends 'base' %}{% block body %}<div class="card"><h1 style="font-weight:400">Customer Service</h1>
{% for id,q,a in [('orders','Where is my order?','Open Your Orders to see status and delivery date.'),
('returns','How do I return an item?','Most items can be returned within 7 days of delivery from Your Orders.'),
('delivery','Is delivery free?','Yes, all items in this demo ship free.'),
('payment','Which payments are accepted?','Cash on delivery, UPI, and cards.'),
('account','How do I change my password?','Open Your Account, then Login and security.')] %}
<details id="{{id}}" style="padding:10px 0;border-bottom:1px solid #ddd"><summary><b>{{q}}</b></summary><p>{{a}}</p></details>{% endfor %}</div>{% endblock %}"""

REGISTER = """{% extends 'base' %}{% block body %}<div class="sign"><h1>Create account</h1>
{% if sent %}<div class="msg">Demo only: accounts are not stored.</div>{% endif %}
<form method="post"><label>Your name</label><input name="n"><label>Mobile number or email</label><input name="e">
<label>Password</label><input name="p" type="password"><button class="btn o">Continue</button></form>
<p style="font-size:12px">Already a customer? <a style="color:#007185" href="/signin">Sign in</a></p></div>{% endblock %}"""

app.jinja_loader.mapping.update(cart=CART, checkout=CHECKOUT, done=DONE, orders=ORDERS, wish=WISH,
                                help=HELP, register=REGISTER)


@app.route("/deals")
def deals():
    return page("list", items=refine(sorted(PRODUCTS, key=lambda p: -p["off"])), title="Today's Deals", sort="")


@app.route("/bestsellers")
def bestsellers():
    return page("list", items=refine(sorted(PRODUCTS, key=lambda p: -p["rating"])), title="Best Sellers", sort="")


@app.post("/cart/add/<int:pid>")
def cart_add(pid):
    if pid not in BY_ID:
        abort(404)
    c = session.get("cart", {})
    c[str(pid)] = min(c.get(str(pid), 0) + request.form.get("qty", 1, type=int), 10)
    session["cart"] = c
    return redirect("/checkout" if request.form.get("buy") else "/cart")


@app.post("/cart/update/<int:pid>")
def cart_update(pid):
    c, q = session.get("cart", {}), request.form.get("qty", 0, type=int)
    if q <= 0:
        c.pop(str(pid), None)
    else:
        c[str(pid)] = min(q, 10)
    session["cart"] = c
    return redirect("/cart")


@app.route("/cart")
def cart():
    ls = lines()
    return page("cart", ls=ls, t=total(ls), n=sum(l["qty"] for l in ls))


@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    ls = lines()
    if not ls:
        return redirect("/cart")
    if request.method == "POST":
        t, oid = total(ls), f"D{random.randint(100, 999)}-{random.randint(1000000, 9999999)}"
        orders = session.get("orders", [])
        orders.append(dict(id=oid, total=t, items=[l["p"]["name"] for l in ls]))
        session["orders"], session["cart"] = orders, {}
        return page("done", who=request.form.get("name", ""), oid=oid, t=t)
    return page("checkout", ls=ls, t=total(ls))


@app.route("/orders")
def orders():
    return page("orders", orders=session.get("orders", []))


@app.route("/wishlist")
def wishlist():
    return page("wish", items=[BY_ID[i] for i in session.get("wish", []) if i in BY_ID])


@app.post("/wishlist/add/<int:pid>")
def wish_add(pid):
    w = session.get("wish", [])
    if pid in BY_ID and pid not in w:
        w.append(pid)
    session["wish"] = w
    return redirect("/wishlist")


@app.post("/wishlist/remove/<int:pid>")
def wish_remove(pid):
    session["wish"] = [i for i in session.get("wish", []) if i != pid]
    return redirect("/wishlist")


@app.route("/help")
def help_page():
    return page("help")


@app.route("/register", methods=["GET", "POST"])
def register():
    return page("register", sent=request.method == "POST")


@app.errorhandler(404)
def nf(e):
    return page("help"), 404


if __name__ == "__main__":
    app.run(debug=True)
