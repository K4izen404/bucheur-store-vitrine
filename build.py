from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent

PRODUCTS = [
    {
        "id": 1,
        "name": "iPhone 15 Pro Max 256 Go",
        "model": "iPhone 15",
        "price": 675000,
        "old_price": 750000,
        "storage": "256 Go",
        "color": "Titanium Naturel",
        "condition": "Neuf",
        "description": "Le meilleur iPhone jamais créé : puce A17 Pro, titane léger, autonomie record. Vendue scellé avec garantie.",
        "image": "uploads/dd4dcbff_iphone15promax_titanium..jpg",
        "stock": 10,
        "featured": True,
    },
    {
        "id": 2,
        "name": "iPhone 15 Pro 128 Go",
        "model": "iPhone 15",
        "price": 585000,
        "old_price": 650000,
        "storage": "128 Go",
        "color": "Bleu Titane",
        "condition": "Neuf",
        "description": "Puce A17 Pro et bouton Action. Vendue scellé, 1 an de garantie.",
        "image": "uploads/dfe6a871_iphone15pro_blue.jpeg",
        "stock": 4,
        "featured": True,
    },
    {
        "id": 3,
        "name": "iPhone 15 128 Go",
        "model": "iPhone 15",
        "price": 450000,
        "old_price": 500000,
        "storage": "128 Go",
        "color": "Vert",
        "condition": "Neuf",
        "description": "Écran Super Retina XDR 6,1 pouces, Dynamic Island. Idéal pour un premier iPhone.",
        "image": "uploads/96a3547c_iphone15_green..jpeg",
        "stock": 10,
        "featured": False,
    },
    {
        "id": 4,
        "name": "iPhone 14 128 Go",
        "model": "iPhone 14",
        "price": 380000,
        "old_price": None,
        "storage": "128 Go",
        "color": "Minuit",
        "condition": "Neuf",
        "description": "Excellent rapport qualité/prix : puce A15 Bionic, double appareil photo 12 Mpx.",
        "image": "uploads/15adfd3e_iphone14_black.jpeg",
        "stock": 10,
        "featured": False,
    },
    {
        "id": 5,
        "name": "iPhone 13 128 Go",
        "model": "iPhone 13",
        "price": 300000,
        "old_price": 350000,
        "storage": "128 Go",
        "color": "Rouge (PRODUCT)",
        "condition": "Reconditionné A+",
        "description": "Reconditionné état A+ : batterie 100%, aucune rayure. Livré avec chargeur.",
        "image": "uploads/096da1e4_iphone13_red.jpg.jpeg",
        "stock": 4,
        "featured": False,
    },
    {
        "id": 6,
        "name": "iPhone 12 64 Go",
        "model": "iPhone 12",
        "price": 220000,
        "old_price": None,
        "storage": "64 Go",
        "color": "Bleu Pacifique",
        "condition": "Reconditionné A",
        "description": "Parfait pour débuter : écran OLED, 5G, Face ID. Reconditionné avec garantie 3 mois.",
        "image": "uploads/d2d56a3e_iphone12_blue..jpeg",
        "stock": 11,
        "featured": False,
    },
]

WHATSAPP = "https://wa.me/221777572776?text=Bonjour%20B%C3%BBcheur%20%C3%89tudes%20%26%20Business%2C%20j%27ai%20une%20question"


def money(value):
    return f"{value:,.0f} F".replace(",", " ")


def discount(product):
    return round((1 - product["price"] / product["old_price"]) * 100)


def stock_label(stock):
    if stock <= 0:
        return "Rupture"
    if stock <= 3:
        return f"Plus que {stock} en stock"
    return "En stock"


def card(product):
    sale = ""
    old = ""
    if product["old_price"] and product["old_price"] > product["price"]:
        sale = f'<span class="badge-sale">-{discount(product)}%</span>'
        old = f'<span class="old">{money(product["old_price"])}</span>'
    out = " out" if product["stock"] <= 0 else ""
    return f'''<a href="produit-{product["id"]}.html" class="card reveal" style="display:block;"
   data-model="{product["model"]}" data-color="{product["color"]}" data-storage="{product["storage"]}" data-condition="{product["condition"]}" data-price="{product["price"]}" data-name="{product["name"]}">
  <div class="card-img">
    {sale}
    <img src="assets/{product["image"]}" alt="{product["name"]}" loading="lazy">
    <span class="badge-stock{out}">{stock_label(product["stock"])}</span>
  </div>
  <div class="card-body">
    <div class="model">{product["model"]}</div>
    <h3>{product["name"]}</h3>
    <div class="specs">{product["storage"]} · {product["color"]} · {product["condition"]}</div>
    <div class="card-price"><span class="now">{money(product["price"])}</span>{old}</div>
  </div>
</a>'''


def nav(active=""):
    def cls(name):
        return ' class="active"' if active == name else ""

    return f'''<div class="demo-bar">Vitrine de démonstration — design et parcours réels, achats simulés · <a href="https://github.com/K4izen404/bucheur-store" target="_blank" rel="noopener">Voir le projet complet</a></div>
<header>
  <nav class="navbar">
    <a href="index.html" class="brand">
      <img src="assets/uploads/logo.jpg" alt="Bûcheur Études & Business">
      <span>BÛCHEUR <em>ÉTUDES &amp; BUSINESS</em></span>
    </a>
    <button class="menu-toggle" aria-label="Menu">☰</button>
    <div class="nav-links">
      <a href="index.html"{cls("home")}>Accueil</a>
      <a href="catalogue.html"{cls("catalog")}>Catalogue</a>
      <a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a>
      <a href="compte.html"{cls("account")}>Connexion</a>
    </div>
    <a href="panier.html" class="cart-btn"{cls("cart")}>🛒 <span>Panier</span><span class="cart-badge">0</span></a>
  </nav>
</header>'''


def footer():
    return '''<footer>
  <div class="footer-grid">
    <div>
      <h4>Bûcheur Études & Business</h4>
      <p>Votre boutique en ligne de confiance pour les iPhones. Produits authentiques, prix justes et livraison rapide partout au Sénégal.</p>
    </div>
    <div>
      <h4>Liens rapides</h4>
      <a href="catalogue.html">Catalogue</a>
      <a href="panier.html">Panier</a>
      <a href="compte.html">Mon compte</a>
      <a href="admin.html">Aperçu admin</a>
    </div>
    <div>
      <h4>Contact</h4>
      <p>Paiement : Wave · Orange Money · À la livraison</p>
      <p style="margin-top:8px;">📞 <a href="https://wa.me/221777572776" target="_blank" rel="noopener">+221 77 757 27 76</a></p>
      <p>📍 Rufisque & Nord-Foire</p>
      <p>🇸🇳 Sénégal</p>
    </div>
  </div>
  <div class="footer-bottom">© 2026 Bûcheur Études & Business — Tous droits réservés · Vitrine statique</div>
</footer>
<a href="https://wa.me/221777572776?text=Bonjour%20B%C3%BBcheur%20%C3%89tudes%20%26%20Business%2C%20je%20souhaite%20des%20informations" target="_blank" rel="noopener" class="whatsapp-float" aria-label="Discuter sur WhatsApp">💬</a>'''


def page(title, active, content, admin=False):
    extra = '<link rel="stylesheet" href="assets/css/vitrine.css">'
    if admin:
        extra += '\n  <link rel="stylesheet" href="assets/css/admin.css">'
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Vitrine de présentation du site e-commerce Bûcheur Études & Business — iPhone au Sénégal.">
  <title>{title} · Bûcheur Études &amp; Business</title>
  <link rel="icon" href="assets/uploads/logo.jpg">
  <link rel="stylesheet" href="assets/css/style.css">
  {extra}
</head>
<body>
  {nav(active)}
  <main>
    <div class="toasts" id="toast-container" aria-live="polite"></div>
    {content}
  </main>
  {footer()}
  <script src="assets/js/products.js"></script>
  <script src="assets/js/demo.js"></script>
</body>
</html>
'''


def steps(step):
    def done(n):
        return " done" if step >= n else ""

    def num(n):
        return "✓" if step > n else str(n)

    return f'''<div class="steps-bar" role="navigation" aria-label="Étapes de commande">
  <div class="step{done(1)}"><span class="step-num">{num(1)}</span><span class="step-label">Infos</span></div>
  <div class="step-line{done(2)}"></div>
  <div class="step{done(2)}"><span class="step-num">{num(2)}</span><span class="step-label">Paiement</span></div>
  <div class="step-line{done(3)}"></div>
  <div class="step{done(3)}"><span class="step-num">3</span><span class="step-label">Confirmation</span></div>
</div>'''


def demo_note(text="Cette page est une démonstration statique : aucun formulaire n'envoie de donnée et aucun paiement n'est effectué."):
    return f'<div class="demo-note reveal">👀 {text}</div>'


def index_page():
    featured = [p for p in PRODUCTS if p["featured"]][::-1]
    latest = PRODUCTS[::-1]
    return page("Accueil", "home", f'''
<section class="hero">
  <div class="hero-content reveal">
    <h1>L'iPhone de vos rêves, <span class="grad">au juste prix</span></h1>
    <p>Bûcheur Études &amp; Business — votre boutique en ligne de confiance pour les iPhones au Sénégal. Produits authentiques, paiement sécurisé Wave &amp; Orange Money, livraison rapide.</p>
    <a href="catalogue.html" class="btn btn-gold">Découvrir le catalogue →</a>
    <div class="hero-badges">
      <span>✅ 100% authentique</span>
      <span>💰 Wave &amp; Orange Money</span>
      <span>🚚 Livraison rapide</span>
    </div>
  </div>
  <div class="hero-visual reveal d2">
    <div class="hero-phone"><div class="p-screen">📱</div></div>
    <div class="hero-chip c1">💎 <b>Authentique</b> garanti</div>
    <div class="hero-chip c2">⚡ <b>Payez</b> par Wave</div>
  </div>
</section>
{demo_note()}
<section class="section">
  <div class="section-head reveal"><h2>⭐ Produits en vedette</h2><a href="catalogue.html" class="more">Tout voir →</a></div>
  <div class="grid">{''.join(card(p) for p in featured)}</div>
</section>
<section class="section" style="padding-top:0;">
  <div class="section-head reveal"><h2>🔥 Nouveautés</h2><a href="catalogue.html" class="more">Tout voir →</a></div>
  <div class="grid">{''.join(card(p) for p in latest)}</div>
</section>
<section class="section" style="padding-top:0;">
  <div class="panel reveal" style="display:grid; grid-template-columns: 1fr 1fr; gap: 30px; align-items:center;">
    <div>
      <h2 style="font-size:26px; margin-bottom:12px;">Comment ça marche ?</h2>
      <p style="color:var(--gray); line-height:1.7; margin-bottom:16px;">Un parcours d'achat simple et sécurisé en 3 étapes.</p>
      <ol style="list-style:none; display:grid; gap:14px;">
        <li style="display:flex; gap:12px; align-items:start;"><span style="background:var(--gold); color:var(--dark); width:28px; height:28px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-weight:800; flex-shrink:0;">1</span><span><b>Choisissez votre iPhone</b><br><small style="color:var(--gray);">Parcourez le catalogue et ajoutez au panier.</small></span></li>
        <li style="display:flex; gap:12px; align-items:start;"><span style="background:var(--gold); color:var(--dark); width:28px; height:28px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-weight:800; flex-shrink:0;">2</span><span><b>Payez en ligne</b><br><small style="color:var(--gray);">Wave, Orange Money ou à la livraison.</small></span></li>
        <li style="display:flex; gap:12px; align-items:start;"><span style="background:var(--gold); color:var(--dark); width:28px; height:28px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-weight:800; flex-shrink:0;">3</span><span><b>Recevez votre iPhone</b><br><small style="color:var(--gray);">Livraison rapide partout au Sénégal.</small></span></li>
      </ol>
      <div class="payment-logos" style="margin-top:20px;">
        <span class="pl pl-wave">🌊 Wave</span>
        <span class="pl pl-om">🟠 Orange Money</span>
        <span class="pl pl-cod">💵 À la livraison</span>
      </div>
    </div>
    <div style="text-align:center;">
      <div style="font-size:80px; animation: float 5s ease-in-out infinite;">🛒</div>
      <p style="color:var(--gray); margin-top:10px;">Paiement sécurisé &amp; commande suivie</p>
    </div>
  </div>
</section>
''')


def catalog_page():
    models = sorted({p["model"] for p in PRODUCTS})
    colors = sorted({p["color"] for p in PRODUCTS})
    storages = sorted({p["storage"] for p in PRODUCTS})
    conditions = sorted({p["condition"] for p in PRODUCTS})

    def options(values):
        return "".join(f'<option value="{value}">{value}</option>' for value in values)

    return page("Catalogue", "catalog", f'''
<section class="section">
  <div class="section-head reveal">
    <div><h2>Catalogue</h2><div class="sub" data-result-count>{len(PRODUCTS)} iPhone(s) disponible(s)</div></div>
    <div style="display:flex; gap:10px; align-items:center; flex-wrap:wrap;">
      <input type="text" data-search placeholder="🔍 Rechercher un iPhone…" style="background:var(--dark-3); border:1px solid rgba(255,255,255,0.1); color:var(--white); padding:10px 14px; border-radius:10px; min-width:220px;">
      <select data-sort style="background:var(--dark-3); border:1px solid rgba(255,255,255,0.1); color:var(--white); padding:10px 14px; border-radius:10px;">
        <option value="recent">Plus récents</option>
        <option value="price_asc">Prix croissant</option>
        <option value="price_desc">Prix décroissant</option>
        <option value="name">Nom A-Z</option>
      </select>
    </div>
  </div>
  {demo_note("Les filtres et le tri fonctionnent côté navigateur, comme sur le vrai catalogue.")}
  <button type="button" class="filter-toggle btn btn-outline btn-sm" style="display:none;">⚙️ Filtres</button>
  <div class="split" style="grid-template-columns: 220px 1fr;">
    <aside class="panel reveal d1 filter-aside" style="padding:20px;">
      <h3 style="font-size:14px; margin-bottom:14px;">Filtres</h3>
      <div class="field"><label>Modèle</label><select data-filter="model"><option value="">Tous</option>{options(models)}</select></div>
      <div class="field"><label>Couleur</label><select data-filter="color"><option value="">Toutes</option>{options(colors)}</select></div>
      <div class="field"><label>Stockage</label><select data-filter="storage"><option value="">Tous</option>{options(storages)}</select></div>
      <div class="field"><label>État</label><select data-filter="condition"><option value="">Tous</option>{options(conditions)}</select></div>
      <button type="button" data-reset-filters class="btn btn-outline btn-sm btn-block">✕ Effacer les filtres</button>
    </aside>
    <div>
      <div class="grid" id="catalog-grid" data-grid style="grid-template-columns: repeat(auto-fill, minmax(230px, 1fr));">{''.join(card(p) for p in PRODUCTS)}</div>
      <div class="empty" id="catalog-empty" style="display:none; border:1px dashed rgba(255,255,255,0.15); border-radius:16px;">
        <div class="ico">🔍</div><h3>Aucun produit trouvé</h3><p>Essayez d'autres filtres ou revenez plus tard.</p>
      </div>
    </div>
  </div>
</section>
''')


def product_page(product):
    old = ""
    if product["old_price"]:
        old = f'''<span class="old">{money(product["old_price"])}</span>
          <span class="badge-sale" style="position:static; background:var(--gold); color:var(--dark); font-size:12px; font-weight:800; padding:4px 10px; border-radius:20px;">-{discount(product)}%</span>'''
    specs = ""
    if product["storage"]:
        specs += f'<div class="spec-item"><div class="k">Stockage</div><div class="v">💾 {product["storage"]}</div></div>'
    if product["color"]:
        specs += f'<div class="spec-item"><div class="k">Couleur</div><div class="v">🎨 {product["color"]}</div></div>'
    specs += f'<div class="spec-item"><div class="k">État</div><div class="v">🏷️ {product["condition"]}</div></div>'
    specs += f'<div class="spec-item"><div class="k">Modèle</div><div class="v">📱 {product["model"]}</div></div>'
    related = [p for p in PRODUCTS if p["model"] == product["model"] and p["id"] != product["id"]]
    related_html = ""
    if related:
        related_html = f'''<section class="section" style="padding-top:0;">
  <div class="section-head reveal"><h2>Vous aimerez aussi</h2></div>
  <div class="grid">{''.join(card(p) for p in related)}</div>
</section>'''
    return page(product["name"], "catalog", f'''
<section class="section">
  <div class="product-layout">
    <div class="product-gallery reveal"><img src="assets/{product["image"]}" alt="{product["name"]}"></div>
    <div class="product-info reveal d1">
      <div class="model">{product["model"]} · {product["condition"]}</div>
      <h1>{product["name"]}</h1>
      <div class="product-price"><span class="now">{money(product["price"])}</span>{old}</div>
      <div class="stock-line">✓ En stock{' — plus que ' + str(product["stock"]) + ' disponible(s) !' if product["stock"] <= 3 else ''}</div>
      <div class="spec-grid">{specs}</div>
      <div class="product-desc">{product["description"]}</div>
      <form data-add-cart data-product-id="{product["id"]}" class="demo-form">
        <div class="qty-row">
          <label>Quantité :</label>
          <button type="button" class="cart-qty-btn" data-qty-btn data-dir="minus" style="background:var(--dark-3); border:1px solid rgba(255,255,255,0.12); color:var(--white); width:34px; height:34px; border-radius:9px; cursor:pointer; font-size:16px;">−</button>
          <input type="number" name="qty" value="1" min="1" max="{product["stock"]}">
          <button type="button" data-qty-btn data-dir="plus" style="background:var(--dark-3); border:1px solid rgba(255,255,255,0.12); color:var(--white); width:34px; height:34px; border-radius:9px; cursor:pointer; font-size:16px;">+</button>
        </div>
        <button type="submit" class="btn btn-gold btn-block" style="font-size:16px; padding:15px;">🛒 Ajouter au panier (démo)</button>
      </form>
      <p class="login-hint">Dans le vrai site, vous devez être <a href="compte.html">connecté</a> (compte vérifié) pour commander. <a href="compte.html">Créer un compte</a> en 1 minute.</p>
      <div style="margin-top:16px; display:flex; gap:10px; flex-wrap:wrap;">
        <span class="payment-logos"><span class="pl pl-wave">🌊 Wave</span><span class="pl pl-om">🟠 OM</span><span class="pl pl-cod">💵 Livraison</span></span>
      </div>
    </div>
  </div>
</section>
{related_html}
''')


def cart_page():
    return page("Panier", "cart", f'''
<section class="section">
  <div class="section-head reveal"><h2>🛒 Mon panier</h2><span class="sub" data-cart-count>0 article(s)</span></div>
  {demo_note("Le panier est simulé dans votre navigateur : ajoutez des produits depuis le catalogue.")}
  <div class="split">
    <div class="panel reveal">
      <h3>Articles</h3>
      <div id="cart-items"></div>
    </div>
    <div class="panel reveal d1">
      <h3>Récapitulatif</h3>
      <div class="summary-line"><span>Sous-total</span><span data-cart-total>0 F</span></div>
      <div class="summary-line"><span>Livraison</span><span>À convenir</span></div>
      <div class="summary-line total"><span>Total</span><span data-cart-total>0 F</span></div>
      <a href="commande.html" class="btn btn-gold btn-block mt" style="font-size:16px;">Commander →</a>
      <a href="catalogue.html" class="btn btn-outline btn-block mt">Continuer mes achats</a>
    </div>
  </div>
</section>
''')


def checkout_page():
    return page("Commande", "cart", f'''
<section class="section">
  {steps(1)}
  <div class="section-head reveal"><h2>Finaliser ma commande</h2></div>
  {demo_note()}
  <div class="split">
    <form class="panel reveal demo-form" style="grid-column:1;">
      <h3>👤 Vos informations</h3>
      <div class="field"><label for="co-name">Nom complet *</label><input type="text" id="co-name" name="name" required value="Amina Diallo"></div>
      <div class="field"><label for="co-phone">Téléphone * <span class="tag-line">(ex : 77 123 45 67)</span></label><input type="tel" id="co-phone" name="phone" required placeholder="77 000 00 00" value="77 123 45 67"></div>
      <div class="field"><label for="co-email">Email (optionnel)</label><input type="email" id="co-email" name="email" value="amina.diallo@example.com"></div>
      <div class="field"><label for="co-address">Adresse de livraison</label><input type="text" id="co-address" name="address" required placeholder="Quartier, ville…" value="Rufisque, Dakar"></div>
      <div class="field"><label for="co-note">Note (optionnel)</label><textarea id="co-note" name="note" placeholder="Précisions sur la livraison…"></textarea></div>
      <h3 style="margin-top:20px;">💳 Moyen de paiement</h3>
      <div class="pay-methods">
        <label class="pay-method"><input type="radio" name="payment_method" value="wave" checked><span class="pm-ico pm-wave">W</span><span><span class="pm-name">Wave</span><br><span class="pm-desc">Paiement instantané via votre compte Wave</span></span></label>
        <label class="pay-method" style="opacity:0.6;"><input type="radio" name="payment_method" value="om" disabled><span class="pm-ico pm-om">OM</span><span><span class="pm-name">Orange Money <span class="badge-pill" style="background:rgba(249,115,22,0.15); color:var(--orange);">Bientôt</span></span><br><span class="pm-desc">Disponible très prochainement</span></span></label>
        <label class="pay-method"><input type="radio" name="payment_method" value="cod"><span class="pm-ico pm-cod">💵</span><span><span class="pm-name">À la livraison</span><br><span class="pm-desc">Payez en espèces à la réception</span></span></label>
      </div>
      <button type="submit" class="btn btn-gold btn-block mt" style="font-size:16px; padding:15px;">Confirmer la commande →</button>
    </form>
    <div class="panel reveal d1">
      <h3>Récapitulatif</h3>
      <div id="order-items"></div>
      <div class="summary-line total"><span>Total</span><span data-cart-total>0 F</span></div>
      <div style="margin-top:14px; padding:12px; background:var(--dark-3); border-radius:10px; font-size:12.5px; color:var(--gray);">🔒 Paiement sécurisé — vos données sont protégées.</div>
      <a href="paiement.html" class="btn btn-outline btn-block mt">Voir l'étape suivante →</a>
    </div>
  </div>
</section>
''')


def payment_page():
    return page("Paiement", "cart", f'''
<section class="section">
  {steps(2)}
  <div class="payment-card panel reveal">
    {demo_note("Écran de paiement Wave reproduit à titre de démonstration.")}
    <div class="pm-ico-big pm-wave" style="background:linear-gradient(120deg,#38bdf8,#0ea5e9); color:#06222e;">W</div>
    <h2>Paiement Wave</h2>
    <p style="color:var(--gray);">Commande n°1042 · <b style="color:var(--gold);" data-cart-total>0 F</b></p>
    <ol class="steps">
      <li><b>1.</b> Ouvrez votre application Wave et payez le montant exact indiqué au numéro Bûcheur.</li>
      <li><b>2.</b> Copiez la <b>référence de la transaction</b> (ex : TCN4Y4ZC3FM) affichée après le paiement.</li>
      <li><b>3.</b> Collez-la ci-dessous et validez. Nous confirmons votre paiement sur notre compte.</li>
    </ol>
    <a href="#" data-demo-action="Paiement Wave simulé — aucune transaction réelle." class="btn btn-wave btn-block" style="font-size:16px; padding:15px;">🌊 Payer avec Wave</a>
    <p style="color:var(--gray); margin:10px 0 16px;">Dans le vrai site, ce bouton ouvre le lien Wave sécurisé dans un nouvel onglet.</p>
    <form class="demo-form" style="margin-top:6px;">
      <label for="ref" style="display:block; margin-bottom:8px;">Référence de votre paiement Wave</label>
      <input id="ref" type="text" required minlength="12" maxlength="15" placeholder="Ex : TCN4Y4ZC3FM" style="width:100%; padding:13px; font-size:15px; border-radius:12px; border:1px solid rgba(255,255,255,0.12); background:var(--dark-3); color:var(--white); margin-bottom:14px;">
      <button class="btn btn-gold btn-block" style="padding:14px;">J'ai payé — Valider ma référence</button>
    </form>
    <a href="succes.html" class="btn btn-outline btn-block mt">Voir la confirmation →</a>
  </div>
</section>
''')


def success_page():
    return page("Commande confirmée", "cart", f'''
<section class="success-wrap">
  {steps(3)}
  <div class="checkmark"><svg viewBox="0 0 52 52"><path fill="none" stroke-width="5" d="M14 27 l8 8 l16 -16" /></svg></div>
  <h1>Merci, Amina ! 🎉</h1>
  <p class="sub">Votre commande n°<b style="color:var(--gold);">1042</b> a bien été enregistrée.</p>
  {demo_note("Confirmation simulée pour la vitrine.")}
  <div class="success-order">
    <div class="so-row"><span>Commande</span><span><b>#1042</b></span></div>
    <div class="so-row"><span>Total</span><span><b style="color:var(--gold);" data-cart-total>0 F</b></span></div>
    <div class="so-row"><span>Paiement</span><span>🌊 Wave</span></div>
    <div class="so-row"><span>Statut paiement</span><span class="badge-pill badge-pending">En attente de validation</span></div>
    <div class="so-row"><span>iPhone 15 Pro Max 256 Go × 1</span><span>675 000 F</span></div>
  </div>
  <p style="color:var(--gray); margin-bottom:24px;">Votre référence (TCN4Y4ZC3FM) est enregistrée. Nous validons votre paiement et vous confirmerons par email.</p>
  <a href="compte.html" class="btn btn-outline" style="margin-bottom:14px;">Suivre ma commande</a><br>
  <a href="catalogue.html" class="btn btn-gold">Continuer mes achats</a>
</section>
''')


def progress(status_index):
    labels = ["Reçue", "Préparée", "Expédiée", "Livrée"]
    parts = []
    for index, label in enumerate(labels):
        done = " done" if index < status_index else ""
        parts.append(f'<div class="progress-step{done}"><span class="progress-dot"></span><span class="progress-label">{label}</span></div>')
        if index < len(labels) - 1:
            line = " done" if index < status_index else ""
            parts.append(f'<div class="progress-line{line}"></div>')
    return f'<div class="order-progress" role="img" aria-label="Progression de la commande">{"".join(parts)}</div>'


def account_page():
    return page("Mon compte", "account", f'''
<section class="section">
  <div class="section-head reveal"><h2>👤 Mon compte</h2><a href="index.html" class="btn btn-outline btn-sm">Déconnexion (démo)</a></div>
  {demo_note()}
  <div class="panel reveal" style="max-width:560px; margin-bottom:30px;">
    <h3>Profil</h3>
    <div class="summary-line"><span>Nom</span><span><b>Amina Diallo</b></span></div>
    <div class="summary-line"><span>Email</span><span>amina.diallo@example.com <span class="badge-pill badge-paid">✓ Vérifié</span></span></div>
    <div class="summary-line"><span>Téléphone</span><span>77 123 45 67</span></div>
    <div class="summary-line"><span>Membre depuis</span><span>2026-08-14</span></div>
  </div>
  <div class="panel reveal" style="max-width:560px; margin-bottom:30px;">
    <h3>🔒 Changer mon mot de passe</h3>
    <form class="demo-form">
      <div class="field"><label for="pw-current">Mot de passe actuel</label><input type="password" id="pw-current" required placeholder="••••••••"></div>
      <div class="field"><label for="pw-new">Nouveau mot de passe</label><input type="password" id="pw-new" required placeholder="Minimum 8 caractères"></div>
      <div class="field"><label for="pw-confirm">Confirmer le nouveau mot de passe</label><input type="password" id="pw-confirm" required placeholder="••••••••"></div>
      <button type="submit" class="btn btn-gold btn-block">Mettre à jour mon mot de passe</button>
    </form>
  </div>
  <div class="section-head reveal" style="margin-top:30px;"><h2>📦 Mes commandes</h2></div>
  <div class="panel reveal">
    <div class="cart-item" style="grid-template-columns: 1fr auto auto;">
      <div><h4>Commande #1042 — 2026-11-24 14:32</h4><div class="price">675 000 F</div></div>
      <span class="badge-pill badge-pending">En attente de validation</span>
      <span class="badge-pill" style="background:rgba(212,175,55,0.15); color:var(--gold);">En cours de préparation</span>
    </div>
    <div style="grid-column: 1 / -1; padding: 14px 0 6px;">
      {progress(2)}
      <div style="color:var(--gold); margin-top:8px;">📦 Livraison prévue : 28 novembre 2026</div>
    </div>
    <div class="cart-item" style="grid-template-columns: 1fr auto auto; border-top:1px solid rgba(255,255,255,0.07);">
      <div><h4>Commande #1038 — 2026-11-12 09:18</h4><div class="price">300 000 F</div></div>
      <span class="badge-pill badge-paid">Payé</span>
      <span class="badge-pill" style="background:rgba(212,175,55,0.15); color:var(--gold);">Livrée</span>
    </div>
    <div style="grid-column: 1 / -1; padding: 14px 0 6px;">{progress(4)}</div>
  </div>
</section>
''')


def sidebar(active):
    def link(href, label, key):
        cls = ' class="active"' if active == key else ""
        return f'<a href="{href}"{cls}>{label}</a>'

    return f'''<div class="admin-layout">
  <aside class="sidebar">
    <div class="brand"><img src="assets/uploads/logo.jpg" alt=""><span>BÛCHEUR<em>ÉTUDES &amp; BUSINESS</em></span></div>
    {link("admin.html", "📊 Tableau de bord", "dash")}
    {link("admin-produits.html", "📦 Produits", "products")}
    {link("admin-commandes.html", "🧾 Commandes", "orders")}
    <a href="#" data-demo-action="Gestion des utilisateurs — écran non inclus dans la vitrine.">👥 Utilisateurs</a>
    <a href="#" data-demo-action="Réglages — écran non inclus dans la vitrine.">⚙️ Réglages</a>
    <div class="spacer"></div>
    <a href="index.html">🌐 Voir le site</a>
    <a href="#" data-demo-action="Déconnexion simulée.">🚪 Déconnexion</a>
  </aside>
  <div class="main">'''


def admin_wrap(active, body):
    return page("Espace Admin", "", sidebar(active) + body + '</div>', admin=True)


def admin_dashboard():
    bars = [("Lun", 180000), ("Mar", 260000), ("Mer", 120000), ("Jeu", 320000), ("Ven", 210000), ("Sam", 410000), ("Dim", 375000)]
    maxv = max(v for _, v in bars)
    bar_html = "".join(f'<div class="bar-col"><div class="val">{v // 1000}k</div><div class="bar" style="height:{int(v / maxv * 100)}%;" title="{money(v)}"></div><div class="day">{d}</div></div>' for d, v in bars)
    return admin_wrap("dash", f'''
  <div class="page-title">📊 Tableau de bord <span class="demo-pill">Données d'exemple</span></div>
  {demo_note("Aperçu de l'interface admin : les chiffres sont fictifs.")}
  <div class="cards-row">
    <div class="stat-card"><div class="label">Chiffre d'affaires total</div><div class="value gold">1 875 000 F</div></div>
    <div class="stat-card"><div class="label">CA aujourd'hui</div><div class="value green">450 000 F</div></div>
    <div class="stat-card"><div class="label">CA 7 derniers jours</div><div class="value blue">1 125 000 F</div></div>
    <div class="stat-card"><div class="label">Commandes</div><div class="value">12</div></div>
    <div class="stat-card"><div class="label">Paiements en attente</div><div class="value orange">2</div></div>
    <div class="stat-card"><div class="label">Stock faible (≤ 3)</div><div class="value red">2</div></div>
  </div>
  <div class="cards-row">
    <div class="stat-card"><div class="label">Revenus Wave</div><div class="value blue">1 425 000 F</div></div>
    <div class="stat-card"><div class="label">Revenus Orange Money</div><div class="value orange">0 F</div></div>
  </div>
  <div class="panel">
    <h3>📈 Chiffre d'affaires — 7 derniers jours</h3>
    <div class="bars">{bar_html}</div>
  </div>
  <div class="split" style="display:grid; grid-template-columns: 1fr 1fr; gap: 20px;">
    <div class="panel">
      <h3>🏆 Produits les plus vendus</h3>
      <table><tr><th>Produit</th><th>Qté</th><th>CA</th></tr>
        <tr><td>iPhone 15 Pro Max 256 Go</td><td>4</td><td style="color:var(--gold); font-weight:700;">2 700 000 F</td></tr>
        <tr><td>iPhone 15 Pro 128 Go</td><td>3</td><td style="color:var(--gold); font-weight:700;">1 755 000 F</td></tr>
        <tr><td>iPhone 13 128 Go</td><td>2</td><td style="color:var(--gold); font-weight:700;">600 000 F</td></tr>
      </table>
    </div>
    <div class="panel">
      <h3>🕐 Dernières commandes</h3>
      <table><tr><th>#</th><th>Client</th><th>Total</th><th>Statut</th></tr>
        <tr><td><a href="admin-commandes.html">#1042</a></td><td>Amina Diallo</td><td style="font-weight:700;">675 000 F</td><td><span class="badge-pill badge-pending">En attente</span></td></tr>
        <tr><td><a href="admin-commandes.html">#1041</a></td><td>Moussa Fall</td><td style="font-weight:700;">585 000 F</td><td><span class="badge-pill badge-paid">Payé</span></td></tr>
        <tr><td><a href="admin-commandes.html">#1040</a></td><td>Fatou Ndiaye</td><td style="font-weight:700;">450 000 F</td><td><span class="badge-pill badge-paid">Payé</span></td></tr>
        <tr><td><a href="admin-commandes.html">#1039</a></td><td>Ibrahima Sy</td><td style="font-weight:700;">380 000 F</td><td><span class="badge-pill badge-paid">Payé</span></td></tr>
      </table>
    </div>
  </div>
''')


def admin_products():
    rows = []
    for product in PRODUCTS:
        rows.append(f'''<tr>
      <td><img class="thumb" src="assets/{product["image"]}" alt=""></td>
      <td><b>{product["name"]}</b></td>
      <td>{product["model"]}</td>
      <td style="color:var(--gold); font-weight:700;">{money(product["price"])}</td>
      <td style="color:{'var(--red)' if product["stock"] <= 3 else 'var(--green)'}; font-weight:700;">{product["stock"]}</td>
      <td><span class="badge-pill badge-order">{product["condition"]}</span></td>
      <td>{'⭐' if product["featured"] else '—'}</td>
      <td style="white-space:nowrap;">
        <a href="#" data-demo-action="Modification simulée." class="btn btn-outline btn-sm">Modifier</a>
        <button type="button" data-demo-action="Suppression simulée." class="btn btn-red btn-sm">Suppr.</button>
      </td>
    </tr>''')
    return admin_wrap("products", f'''
  <div class="page-title"><span>📦 Produits</span><button type="button" data-demo-action="Ajout de produit simulé." class="btn btn-gold">+ Ajouter un produit</button></div>
  {demo_note("Table des produits avec actions simulées.")}
  <div class="panel">
    <table>
      <tr><th></th><th>Nom</th><th>Modèle</th><th>Prix</th><th>Stock</th><th>État</th><th>Vedette</th><th>Actions</th></tr>
      {''.join(rows)}
    </table>
  </div>
''')


def admin_orders():
    demo_orders = [
        (1042, "Amina Diallo", "77 123 45 67", "Rufisque", 675000, "🌊 Wave", "En attente", "pending", "En cours de préparation", "2026-11-24 14:32"),
        (1041, "Moussa Fall", "76 456 78 90", "Nord-Foire", 585000, "🌊 Wave", "Payé", "paid", "Expédiée", "2026-11-23 10:05"),
        (1040, "Fatou Ndiaye", "78 112 23 34", "Dakar", 450000, "🌊 Wave", "Payé", "paid", "Livrée", "2026-11-22 16:48"),
        (1039, "Ibrahima Sy", "77 901 12 13", "Pikine", 380000, "💵 Livraison", "Payé", "paid", "Livrée", "2026-11-20 08:12"),
    ]
    rows = []
    for number, customer, phone, address, total, method, pay_label, pay_cls, status, created in demo_orders:
        rows.append(f'''<tr>
      <td><b>#{number}</b></td>
      <td>{customer}</td>
      <td>{phone}<br><a href="https://wa.me/221771234567" target="_blank" rel="noopener" style="font-size:11.5px;">💬 WhatsApp</a></td>
      <td style="color:var(--gray); font-size:12.5px;">{address}</td>
      <td style="color:var(--gold); font-weight:700;">{money(total)}</td>
      <td>{method}</td>
      <td><span class="badge-pill badge-{pay_cls}">{pay_label}</span></td>
      <td><span class="badge-pill badge-order">{status}</span></td>
      <td><select style="min-width:150px;" data-demo-action="Changement de statut simulé."><option>{status}</option><option>Livrée</option><option>Expédiée</option></select></td>
      <td style="color:var(--gray); font-size:12.5px;">{created}</td>
    </tr>''')
    return admin_wrap("orders", f'''
  <div class="page-title">🧾 Commandes</div>
  {demo_note("Liste de commandes fictive pour la démonstration.")}
  <form class="filters demo-form">
    <select><option>Statut commande : tous</option><option>En cours de préparation</option><option>Expédiée</option><option>Livrée</option></select>
    <select><option>Paiement : tous</option><option>Payé</option><option>En attente</option></select>
  </form>
  <div class="panel">
    <table>
      <tr><th>#</th><th>Client</th><th>Téléphone</th><th>Adresse</th><th>Total</th><th>Paiement</th><th>Statut paiement</th><th>Statut</th><th>Modifier</th><th>Date</th></tr>
      {''.join(rows)}
    </table>
  </div>
''')


(ROOT / "assets" / "js" / "products.js").write_text(
    "window.PRODUCTS = " + json.dumps(PRODUCTS, ensure_ascii=False, indent=2) + ";\n",
    encoding="utf-8",
)

pages = {
    "index.html": index_page(),
    "catalogue.html": catalog_page(),
    "panier.html": cart_page(),
    "commande.html": checkout_page(),
    "paiement.html": payment_page(),
    "succes.html": success_page(),
    "compte.html": account_page(),
    "admin.html": admin_dashboard(),
    "admin-produits.html": admin_products(),
    "admin-commandes.html": admin_orders(),
}
for product in PRODUCTS:
    pages[f"produit-{product['id']}.html"] = product_page(product)

for name, html in pages.items():
    (ROOT / name).write_text(html, encoding="utf-8")

print(f"{len(pages)} pages générées")
