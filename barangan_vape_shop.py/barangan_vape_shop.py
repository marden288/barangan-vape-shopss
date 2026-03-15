from flask import Flask, render_template_string
import os

app = Flask(__name__)

PRODUCTS = [
    {"id": 1, "name": "Neon Drift", "category": "Disposable", "price": 12.99, "flavor": "Mango Ice", "puffs": 5000, "nicotine": "5%", "rating": 4.8, "badge": "BESTSELLER"},
    {"id": 2, "name": "VoidPod X", "category": "Pod System", "price": 34.99, "flavor": "Device Only", "puffs": None, "nicotine": None, "rating": 4.9, "badge": "NEW"},
    {"id": 3, "name": "Frost Breaker", "category": "Disposable", "price": 14.99, "flavor": "Blueberry Mint", "puffs": 6000, "nicotine": "3%", "rating": 4.7, "badge": None},
    {"id": 4, "name": "Ember Series", "category": "Mod Kit", "price": 59.99, "flavor": "Device Only", "puffs": None, "nicotine": None, "rating": 4.6, "badge": "HOT"},
    {"id": 5, "name": "Cloud Chaser", "category": "Disposable", "price": 13.49, "flavor": "Watermelon Lush", "puffs": 5000, "nicotine": "5%", "rating": 4.5, "badge": None},
    {"id": 6, "name": "Salt Rush 50", "category": "E-Liquid", "price": 17.99, "flavor": "Strawberry Kiwi", "puffs": None, "nicotine": "50mg", "rating": 4.8, "badge": "SALE"},
]

TESTIMONIALS = [
    {"name": "Jake R.", "text": "Best vape shop online. Fast shipping, legit products, and the customer service actually replies.", "stars": 5},
    {"name": "Maria T.", "text": "The VoidPod X changed my whole experience. Couldn't find it anywhere else at this price.", "stars": 5},
    {"name": "Chris B.", "text": "Love the variety. Stocking up on Frost Breaker every month now. Obsessed.", "stars": 5},
]

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>VOIDSMOKE – Premium Vape Shop</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap" rel="stylesheet">
<style>
  :root {
    --bg: #080a0f;
    --surface: #0f1219;
    --surface2: #151b26;
    --border: #1e2635;
    --accent: #00e5ff;
    --accent2: #7c3aed;
    --accent3: #f43f5e;
    --text: #e8edf5;
    --muted: #6b7a96;
    --glow: 0 0 40px rgba(0,229,255,0.15);
  }
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
  html { scroll-behavior: smooth; }
  body {
    background: var(--bg);
    color: var(--text);
    font-family: 'DM Sans', sans-serif;
    font-size: 16px;
    line-height: 1.6;
    overflow-x: hidden;
  }
  /* NOISE OVERLAY */
  body::before {
    content: '';
    position: fixed; inset: 0;
    background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='0.03'/%3E%3C/svg%3E");
    pointer-events: none; z-index: 9999; opacity: 0.4;
  }

  /* NAV */
  nav {
    position: fixed; top: 0; left: 0; right: 0; z-index: 100;
    display: flex; align-items: center; justify-content: space-between;
    padding: 1.2rem 4rem;
    background: rgba(8,10,15,0.85);
    backdrop-filter: blur(20px);
    border-bottom: 1px solid var(--border);
  }
  .logo {
    font-family: 'Syne', sans-serif;
    font-size: 1.5rem; font-weight: 800;
    letter-spacing: 0.12em;
    color: var(--text);
    text-decoration: none;
  }
  .logo span { color: var(--accent); }
  .nav-links { display: flex; gap: 2.5rem; list-style: none; }
  .nav-links a {
    text-decoration: none; color: var(--muted);
    font-size: 0.85rem; font-weight: 500;
    letter-spacing: 0.08em; text-transform: uppercase;
    transition: color 0.2s;
  }
  .nav-links a:hover { color: var(--accent); }
  .nav-cta {
    background: var(--accent); color: #000;
    padding: 0.6rem 1.4rem; border-radius: 4px;
    font-size: 0.8rem; font-weight: 700;
    letter-spacing: 0.08em; text-transform: uppercase;
    text-decoration: none; transition: all 0.2s;
    box-shadow: 0 0 20px rgba(0,229,255,0.3);
  }
  .nav-cta:hover { background: #fff; box-shadow: 0 0 30px rgba(0,229,255,0.5); }

  /* HERO */
  .hero {
    min-height: 100vh;
    display: flex; align-items: center;
    padding: 6rem 4rem 4rem;
    position: relative; overflow: hidden;
  }
  .hero-bg {
    position: absolute; inset: 0;
    background: radial-gradient(ellipse 80% 60% at 60% 40%, rgba(0,229,255,0.06) 0%, transparent 65%),
                radial-gradient(ellipse 50% 50% at 80% 80%, rgba(124,58,237,0.08) 0%, transparent 60%);
  }
  .hero-lines {
    position: absolute; inset: 0;
    background-image: repeating-linear-gradient(0deg, transparent, transparent 79px, rgba(30,38,53,0.5) 80px),
                      repeating-linear-gradient(90deg, transparent, transparent 79px, rgba(30,38,53,0.5) 80px);
  }
  .hero-content { position: relative; max-width: 680px; }
  .hero-badge {
    display: inline-flex; align-items: center; gap: 0.5rem;
    background: rgba(0,229,255,0.08); border: 1px solid rgba(0,229,255,0.2);
    padding: 0.3rem 0.9rem; border-radius: 100px;
    font-size: 0.75rem; font-weight: 500; letter-spacing: 0.1em;
    text-transform: uppercase; color: var(--accent); margin-bottom: 1.5rem;
  }
  .hero-badge::before { content: '●'; font-size: 0.5rem; animation: pulse 2s infinite; }
  @keyframes pulse { 0%,100%{opacity:1} 50%{opacity:0.3} }
  h1 {
    font-family: 'Syne', sans-serif;
    font-size: clamp(3rem, 7vw, 5.5rem);
    font-weight: 800; line-height: 0.95;
    letter-spacing: -0.02em; margin-bottom: 1.5rem;
  }
  h1 .line2 { color: var(--accent); display: block; }
  h1 .line3 { color: var(--muted); font-weight: 400; font-size: 0.7em; display: block; }
  .hero-sub {
    font-size: 1.05rem; color: var(--muted); max-width: 440px;
    margin-bottom: 2.5rem; line-height: 1.7;
  }
  .hero-actions { display: flex; gap: 1rem; align-items: center; }
  .btn-primary {
    background: var(--accent); color: #000;
    padding: 0.9rem 2rem; border-radius: 4px;
    font-size: 0.85rem; font-weight: 700; letter-spacing: 0.08em;
    text-transform: uppercase; text-decoration: none;
    box-shadow: 0 0 30px rgba(0,229,255,0.3);
    transition: all 0.3s;
  }
  .btn-primary:hover { transform: translateY(-2px); box-shadow: 0 0 50px rgba(0,229,255,0.5); }
  .btn-ghost {
    color: var(--text); padding: 0.9rem 2rem;
    border: 1px solid var(--border); border-radius: 4px;
    font-size: 0.85rem; font-weight: 500; letter-spacing: 0.05em;
    text-decoration: none; transition: all 0.2s;
  }
  .btn-ghost:hover { border-color: var(--accent); color: var(--accent); }
  .hero-stats {
    display: flex; gap: 3rem; margin-top: 4rem;
    padding-top: 3rem; border-top: 1px solid var(--border);
  }
  .stat-num {
    font-family: 'Syne', sans-serif; font-size: 2rem;
    font-weight: 800; color: var(--text);
  }
  .stat-num span { color: var(--accent); }
  .stat-label { font-size: 0.75rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.1em; }
  .hero-visual {
    position: absolute; right: 4rem; top: 50%; transform: translateY(-50%);
    width: 380px; height: 380px;
  }
  .orb {
    position: absolute; border-radius: 50%;
    animation: float 6s ease-in-out infinite;
  }
  .orb-1 { width: 320px; height: 320px; top: 30px; left: 30px;
    background: radial-gradient(circle at 35% 35%, rgba(0,229,255,0.15), rgba(0,229,255,0.03) 60%, transparent);
    border: 1px solid rgba(0,229,255,0.12); }
  .orb-2 { width: 200px; height: 200px; top: 90px; left: 90px;
    background: radial-gradient(circle at 40% 40%, rgba(124,58,237,0.2), transparent 70%);
    border: 1px solid rgba(124,58,237,0.1); animation-delay: -2s; }
  .orb-3 { width: 100px; height: 100px; top: 140px; left: 140px;
    background: radial-gradient(circle, rgba(0,229,255,0.4), rgba(124,58,237,0.3));
    filter: blur(20px); animation-delay: -4s; }
  .vape-icon {
    position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%);
    font-size: 4rem; filter: drop-shadow(0 0 20px rgba(0,229,255,0.5));
  }
  @keyframes float { 0%,100%{transform:translateY(0) rotate(0deg)} 50%{transform:translateY(-20px) rotate(3deg)} }

  /* SECTION BASE */
  section { padding: 6rem 4rem; }
  .section-label {
    font-size: 0.7rem; font-weight: 700; letter-spacing: 0.2em;
    text-transform: uppercase; color: var(--accent); margin-bottom: 0.75rem;
  }
  h2 {
    font-family: 'Syne', sans-serif; font-size: clamp(2rem, 4vw, 3rem);
    font-weight: 800; line-height: 1.1; margin-bottom: 1rem;
  }
  .section-sub { color: var(--muted); max-width: 480px; margin-bottom: 3rem; }

  /* CATEGORIES STRIP */
  .categories {
    background: var(--surface);
    border-top: 1px solid var(--border); border-bottom: 1px solid var(--border);
    padding: 2rem 4rem;
    display: flex; gap: 1rem; overflow-x: auto;
  }
  .cat-pill {
    flex-shrink: 0; display: flex; align-items: center; gap: 0.5rem;
    padding: 0.5rem 1.2rem; border-radius: 100px;
    border: 1px solid var(--border); background: transparent;
    color: var(--muted); font-size: 0.85rem; cursor: pointer;
    transition: all 0.2s; white-space: nowrap;
  }
  .cat-pill:hover, .cat-pill.active {
    border-color: var(--accent); color: var(--accent);
    background: rgba(0,229,255,0.05);
  }

  /* PRODUCTS */
  .products-grid {
    display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
    gap: 1.5rem; margin-top: 3rem;
  }
  .product-card {
    background: var(--surface); border: 1px solid var(--border);
    border-radius: 12px; overflow: hidden;
    transition: all 0.3s; position: relative;
  }
  .product-card:hover {
    border-color: rgba(0,229,255,0.3);
    transform: translateY(-4px);
    box-shadow: 0 20px 40px rgba(0,0,0,0.4), 0 0 30px rgba(0,229,255,0.08);
  }
  .product-img {
    height: 200px; position: relative;
    background: var(--surface2);
    display: flex; align-items: center; justify-content: center;
    overflow: hidden;
  }
  .product-img-bg {
    position: absolute; inset: 0;
    background: radial-gradient(ellipse at center, rgba(0,229,255,0.06), transparent 70%);
  }
  .product-emoji { font-size: 3.5rem; position: relative; z-index: 1; }
  .product-badge {
    position: absolute; top: 12px; right: 12px;
    padding: 0.2rem 0.6rem; border-radius: 4px;
    font-size: 0.65rem; font-weight: 700; letter-spacing: 0.1em;
    text-transform: uppercase;
  }
  .badge-BESTSELLER { background: var(--accent); color: #000; }
  .badge-NEW { background: var(--accent2); color: #fff; }
  .badge-HOT { background: var(--accent3); color: #fff; }
  .badge-SALE { background: #f59e0b; color: #000; }
  .product-info { padding: 1.25rem; }
  .product-category {
    font-size: 0.7rem; font-weight: 600; letter-spacing: 0.12em;
    text-transform: uppercase; color: var(--muted); margin-bottom: 0.3rem;
  }
  .product-name {
    font-family: 'Syne', sans-serif; font-size: 1.1rem;
    font-weight: 700; margin-bottom: 0.5rem;
  }
  .product-meta { display: flex; gap: 1rem; margin-bottom: 1rem; }
  .product-meta span {
    font-size: 0.75rem; color: var(--muted);
    display: flex; align-items: center; gap: 0.25rem;
  }
  .product-footer { display: flex; align-items: center; justify-content: space-between; }
  .product-price {
    font-family: 'Syne', sans-serif; font-size: 1.3rem;
    font-weight: 800; color: var(--accent);
  }
  .add-btn {
    background: transparent; border: 1px solid var(--border);
    color: var(--text); padding: 0.5rem 1rem;
    border-radius: 6px; cursor: pointer; font-size: 0.8rem;
    font-weight: 600; transition: all 0.2s;
  }
  .add-btn:hover { border-color: var(--accent); color: var(--accent); background: rgba(0,229,255,0.05); }
  .stars { color: #f59e0b; font-size: 0.8rem; margin-bottom: 0.5rem; }

  /* FEATURES */
  .features { background: var(--surface); }
  .features-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 2rem; }
  .feature-card {
    padding: 2rem; border-radius: 12px;
    border: 1px solid var(--border); background: var(--bg);
    position: relative; overflow: hidden;
    transition: border-color 0.3s;
  }
  .feature-card:hover { border-color: rgba(0,229,255,0.3); }
  .feature-card::before {
    content: ''; position: absolute; top: 0; left: 0; right: 0; height: 2px;
    background: linear-gradient(90deg, transparent, var(--accent), transparent);
    opacity: 0; transition: opacity 0.3s;
  }
  .feature-card:hover::before { opacity: 1; }
  .feature-icon { font-size: 2rem; margin-bottom: 1rem; }
  .feature-title { font-family: 'Syne', sans-serif; font-size: 1rem; font-weight: 700; margin-bottom: 0.5rem; }
  .feature-text { font-size: 0.875rem; color: var(--muted); line-height: 1.6; }

  /* TESTIMONIALS */
  .testimonials-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1.5rem; }
  .testimonial-card {
    padding: 2rem; border-radius: 12px;
    border: 1px solid var(--border); background: var(--surface);
  }
  .testimonial-stars { color: #f59e0b; margin-bottom: 1rem; font-size: 0.9rem; }
  .testimonial-text { font-size: 0.95rem; line-height: 1.7; color: var(--muted); margin-bottom: 1.5rem; font-style: italic; }
  .testimonial-name { font-family: 'Syne', sans-serif; font-size: 0.85rem; font-weight: 700; }

  /* AGE GATE BANNER */
  .age-banner {
    background: linear-gradient(90deg, rgba(244,63,94,0.08), rgba(124,58,237,0.08));
    border: 1px solid rgba(244,63,94,0.2);
    padding: 1rem 4rem;
    display: flex; align-items: center; justify-content: center; gap: 1rem;
    font-size: 0.8rem; color: var(--muted); text-align: center;
  }
  .age-icon { color: var(--accent3); font-size: 1.2rem; }

  /* FOOTER */
  footer {
    background: var(--surface); border-top: 1px solid var(--border);
    padding: 4rem; display: grid; grid-template-columns: 2fr 1fr 1fr 1fr; gap: 3rem;
  }
  .footer-brand .logo { display: block; margin-bottom: 1rem; }
  .footer-desc { font-size: 0.85rem; color: var(--muted); line-height: 1.7; max-width: 280px; }
  .footer-col h4 { font-family: 'Syne', sans-serif; font-size: 0.85rem; font-weight: 700; margin-bottom: 1.25rem; letter-spacing: 0.05em; }
  .footer-col ul { list-style: none; display: flex; flex-direction: column; gap: 0.75rem; }
  .footer-col a { text-decoration: none; color: var(--muted); font-size: 0.875rem; transition: color 0.2s; }
  .footer-col a:hover { color: var(--accent); }
  .footer-bottom {
    border-top: 1px solid var(--border);
    padding: 1.5rem 4rem;
    display: flex; justify-content: space-between; align-items: center;
    font-size: 0.78rem; color: var(--muted);
  }

  /* SMOKE ANIMATION */
  .smoke-wrap { position: absolute; bottom: 0; right: 0; width: 600px; height: 300px; overflow: hidden; pointer-events: none; }
  .smoke-particle {
    position: absolute; border-radius: 50%;
    background: radial-gradient(circle, rgba(0,229,255,0.04), transparent);
    animation: rise linear infinite;
  }
  @keyframes rise { 0%{transform:translateY(0) scale(1);opacity:0.5} 100%{transform:translateY(-300px) scale(3);opacity:0} }

  @media(max-width:900px) {
    nav { padding: 1rem 1.5rem; }
    .nav-links { display: none; }
    section, .categories, .age-banner { padding-left: 1.5rem; padding-right: 1.5rem; }
    .hero { padding: 7rem 1.5rem 4rem; }
    .hero-visual { display: none; }
    footer { grid-template-columns: 1fr 1fr; padding: 3rem 1.5rem; }
    .footer-bottom { flex-direction: column; gap: 0.5rem; padding: 1.5rem; }
    .hero-stats { gap: 1.5rem; }
  }
</style>
</head>
<body>

<!-- AGE WARNING BANNER -->
<div class="age-banner">
  <span class="age-icon">⚠️</span>
  <span>This site contains products with nicotine. <strong>You must be 21+ to purchase.</strong> Nicotine is an addictive chemical. Keep out of reach of children.</span>
</div>

<!-- NAV -->
<nav>
  <a href="#" class="logo">VOID<span>SMOKE</span></a>
  <ul class="nav-links">
    <li><a href="#products">Shop</a></li>
    <li><a href="#about">About</a></li>
    <li><a href="#reviews">Reviews</a></li>
    <li><a href="#contact">Contact</a></li>
  </ul>
  <a href="#products" class="nav-cta">Shop Now</a>
</nav>

<!-- HERO -->
<section class="hero" id="home">
  <div class="hero-bg"></div>
  <div class="hero-lines"></div>
  <div class="hero-content">
    <div class="hero-badge">Free Shipping on Orders Over $35</div>
    <h1>
      PREMIUM<br>
      <span class="line2">VAPE SHOP</span>
      <span class="line3">Curated. Trusted. Elite.</span>
    </h1>
    <p class="hero-sub">Discover our hand-picked selection of the finest vaping devices, e-liquids, and accessories. Quality you can feel with every hit.</p>
    <div class="hero-actions">
      <a href="#products" class="btn-primary">Browse Collection</a>
      <a href="#about" class="btn-ghost">Our Story →</a>
    </div>
    <div class="hero-stats">
      <div>
        <div class="stat-num">10K<span>+</span></div>
        <div class="stat-label">Happy Customers</div>
      </div>
      <div>
        <div class="stat-num">200<span>+</span></div>
        <div class="stat-label">Products</div>
      </div>
      <div>
        <div class="stat-num">4.9<span>★</span></div>
        <div class="stat-label">Avg. Rating</div>
      </div>
    </div>
  </div>
  <div class="hero-visual">
    <div class="orb orb-1"></div>
    <div class="orb orb-2"></div>
    <div class="orb orb-3"></div>
    <div class="vape-icon">💨</div>
  </div>
  <div class="smoke-wrap">
    {% for i in range(6) %}
    <div class="smoke-particle" style="
      width:{{60+i*30}}px; height:{{60+i*30}}px;
      left:{{10+i*15}}%;
      bottom:0;
      animation-duration:{{4+i*1.5}}s;
      animation-delay:{{-i*1.2}}s;
    "></div>
    {% endfor %}
  </div>
</section>

<!-- CATEGORIES -->
<div class="categories">
  <button class="cat-pill active">🛍️ All Products</button>
  <button class="cat-pill">💨 Disposables</button>
  <button class="cat-pill">🔋 Pod Systems</button>
  <button class="cat-pill">⚡ Mod Kits</button>
  <button class="cat-pill">🧪 E-Liquids</button>
  <button class="cat-pill">🔧 Accessories</button>
  <button class="cat-pill">🔥 On Sale</button>
  <button class="cat-pill">⭐ Best Sellers</button>
</div>

<!-- PRODUCTS -->
<section id="products">
  <div class="section-label">Our Collection</div>
  <h2>Featured Products</h2>
  <p class="section-sub">Authentic devices and e-liquids from the world's top brands, shipped directly to your door.</p>

  <div class="products-grid">
    {% for product in products %}
    <div class="product-card">
      <div class="product-img">
        <div class="product-img-bg"></div>
        <div class="product-emoji">
          {% if product.category == 'Disposable' %}💨
          {% elif product.category == 'Pod System' %}🔋
          {% elif product.category == 'Mod Kit' %}⚡
          {% else %}🧪{% endif %}
        </div>
        {% if product.badge %}
        <div class="product-badge badge-{{product.badge}}">{{product.badge}}</div>
        {% endif %}
      </div>
      <div class="product-info">
        <div class="product-category">{{product.category}}</div>
        <div class="product-name">{{product.name}}</div>
        <div class="stars">
          {{"★" * product.rating|int}}{{"☆" * (5 - product.rating|int)}} {{product.rating}}
        </div>
        <div class="product-meta">
          {% if product.flavor %}<span>🍑 {{product.flavor}}</span>{% endif %}
          {% if product.puffs %}<span>💨 {{product.puffs}} puffs</span>{% endif %}
          {% if product.nicotine %}<span>⚗️ {{product.nicotine}}</span>{% endif %}
        </div>
        <div class="product-footer">
          <div class="product-price">${{product.price}}</div>
          <button class="add-btn" onclick="addToCart('{{product.name}}')">Add to Cart</button>
        </div>
      </div>
    </div>
    {% endfor %}
  </div>
</section>

<!-- FEATURES -->
<section class="features" id="about">
  <div class="section-label">Why Choose Us</div>
  <h2>The VOIDSMOKE Difference</h2>
  <p class="section-sub">We're not just another vape store. We're obsessives who curate only what we'd use ourselves.</p>
  <div class="features-grid">
    <div class="feature-card">
      <div class="feature-icon">🚀</div>
      <div class="feature-title">Fast Shipping</div>
      <div class="feature-text">Orders placed before 3PM ship same day. Free shipping on all orders over $35. Discreet packaging always.</div>
    </div>
    <div class="feature-card">
      <div class="feature-icon">✅</div>
      <div class="feature-title">100% Authentic</div>
      <div class="feature-text">Every product is verified authentic with manufacturer warranty. We do not carry counterfeits. Ever.</div>
    </div>
    <div class="feature-card">
      <div class="feature-icon">🔒</div>
      <div class="feature-title">Age Verified</div>
      <div class="feature-text">We use strict 21+ age verification at checkout. Responsible retailing is non-negotiable for us.</div>
    </div>
    <div class="feature-card">
      <div class="feature-icon">💬</div>
      <div class="feature-title">Expert Support</div>
      <div class="feature-text">Our team vapes too. Get real advice from people who actually know the products, not a script.</div>
    </div>
  </div>
</section>

<!-- TESTIMONIALS -->
<section id="reviews">
  <div class="section-label">Customer Reviews</div>
  <h2>What People Are Saying</h2>
  <p class="section-sub">Real reviews from real customers. No bots, no incentivized reviews.</p>
  <div class="testimonials-grid">
    {% for t in testimonials %}
    <div class="testimonial-card">
      <div class="testimonial-stars">{{"★" * t.stars}}</div>
      <div class="testimonial-text">"{{t.text}}"</div>
      <div class="testimonial-name">— {{t.name}}</div>
    </div>
    {% endfor %}
  </div>
</section>

<!-- NEWSLETTER -->
<section id="contact" style="background:var(--surface); border-top:1px solid var(--border); text-align:center;">
  <div class="section-label">Stay in the Loop</div>
  <h2>Get 15% Off Your First Order</h2>
  <p class="section-sub" style="margin:0 auto 2rem; text-align:center;">Subscribe for exclusive deals, new arrivals, and restocks. No spam. Unsubscribe anytime.</p>
  <div style="display:flex;gap:0.75rem;max-width:440px;margin:0 auto;">
    <input type="email" placeholder="your@email.com" style="
      flex:1; padding:0.9rem 1.2rem; border-radius:6px;
      background:var(--bg); border:1px solid var(--border);
      color:var(--text); font-family:'DM Sans',sans-serif; font-size:0.9rem;
      outline:none;
    " onfocus="this.style.borderColor='var(--accent)'" onblur="this.style.borderColor='var(--border)'">
    <button onclick="subscribe()" class="btn-primary" style="white-space:nowrap; border:none; cursor:pointer;">Subscribe →</button>
  </div>
  <p style="margin-top:1rem; font-size:0.75rem; color:var(--muted);">By subscribing you confirm you are 21+ years of age.</p>
</section>

<!-- FOOTER -->
<footer>
  <div class="footer-brand">
    <a href="#" class="logo">VOID<span>SMOKE</span></a>
    <p class="footer-desc">Premium vaping products for adults. We believe in quality, transparency, and responsible retail.</p>
  </div>
  <div class="footer-col">
    <h4>Shop</h4>
    <ul>
      <li><a href="#">Disposables</a></li>
      <li><a href="#">Pod Systems</a></li>
      <li><a href="#">Mod Kits</a></li>
      <li><a href="#">E-Liquids</a></li>
      <li><a href="#">Accessories</a></li>
    </ul>
  </div>
  <div class="footer-col">
    <h4>Help</h4>
    <ul>
      <li><a href="#">Shipping Info</a></li>
      <li><a href="#">Returns</a></li>
      <li><a href="#">FAQ</a></li>
      <li><a href="#">Age Verification</a></li>
    </ul>
  </div>
  <div class="footer-col">
    <h4>Company</h4>
    <ul>
      <li><a href="#">About Us</a></li>
      <li><a href="#">Blog</a></li>
      <li><a href="#">Privacy Policy</a></li>
      <li><a href="#">Terms of Service</a></li>
    </ul>
  </div>
</footer>
<div class="footer-bottom">
  <span>© 2025 VOIDSMOKE. All rights reserved. Must be 21+ to purchase.</span>
  <span style="color:var(--muted)">⚠️ Nicotine is addictive. Products not for sale to minors.</span>
</div>

<script>
  // Category filter pills
  document.querySelectorAll('.cat-pill').forEach(pill => {
    pill.addEventListener('click', function() {
      document.querySelectorAll('.cat-pill').forEach(p => p.classList.remove('active'));
      this.classList.add('active');
    });
  });

  function addToCart(name) {
    const btn = event.target;
    btn.textContent = '✓ Added!';
    btn.style.borderColor = 'var(--accent)';
    btn.style.color = 'var(--accent)';
    setTimeout(() => {
      btn.textContent = 'Add to Cart';
      btn.style.borderColor = '';
      btn.style.color = '';
    }, 2000);
  }

  function subscribe() {
    const input = document.querySelector('input[type="email"]');
    if (input.value && input.value.includes('@')) {
      const btn = document.querySelector('#contact .btn-primary');
      btn.textContent = '🎉 Subscribed!';
      input.value = '';
      setTimeout(() => btn.textContent = 'Subscribe →', 3000);
    }
  }

  // Smooth nav highlight on scroll
  const sections = document.querySelectorAll('section[id]');
  window.addEventListener('scroll', () => {
    const scrollY = window.scrollY;
    sections.forEach(section => {
      const top = section.offsetTop - 100;
      const height = section.offsetHeight;
      const id = section.getAttribute('id');
      const link = document.querySelector(`.nav-links a[href="#${id}"]`);
      if (link) {
        if (scrollY >= top && scrollY < top + height) {
          link.style.color = 'var(--accent)';
        } else {
          link.style.color = '';
        }
      }
    });
  });
</script>
</body>
</html>"""

@app.route('/')
def index():
    return render_template_string(
        HTML_TEMPLATE,
        products=PRODUCTS,
        testimonials=TESTIMONIALS
    )

if __name__ == '__main__':
    print("🚀 VOIDSMOKE Vape Shop running at http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)