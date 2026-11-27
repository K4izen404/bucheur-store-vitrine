(function () {
  const products = window.PRODUCTS || [];
  const CartKey = "bucheur_vitrine_cart";
  let cart = { 1: 1 };

  try {
    const saved = localStorage.getItem(CartKey);
    if (saved) cart = JSON.parse(saved) || {};
  } catch (error) {
    cart = { 1: 1 };
  }

  function saveCart() {
    try { localStorage.setItem(CartKey, JSON.stringify(cart)); } catch (error) { void error; }
  }

  function money(value) {
    return new Intl.NumberFormat("fr-FR").format(Math.round(value)) + " F";
  }

  function productById(id) {
    return products.find((product) => String(product.id) === String(id));
  }

  function cartEntries() {
    return Object.keys(cart)
      .map((id) => ({ product: productById(id), qty: Number(cart[id]) || 0 }))
      .filter((entry) => entry.product && entry.qty > 0);
  }

  function cartCount() {
    return cartEntries().reduce((sum, entry) => sum + entry.qty, 0);
  }

  function cartTotal() {
    return cartEntries().reduce((sum, entry) => sum + entry.product.price * entry.qty, 0);
  }

  function showToast(message, type) {
    const container = document.getElementById("toast-container");
    if (!container) return;
    const toast = document.createElement("div");
    toast.className = "flash " + (type || "success");
    toast.textContent = message;
    container.appendChild(toast);
    setTimeout(() => {
      toast.style.transition = "opacity 0.4s";
      toast.style.opacity = "0";
      setTimeout(() => toast.remove(), 400);
    }, 3500);
  }

  window.showToast = showToast;

  function updateBadge(bump) {
    document.querySelectorAll(".cart-badge").forEach((badge) => {
      badge.textContent = String(cartCount());
      if (bump) {
        badge.classList.remove("bump");
        void badge.offsetWidth;
        badge.classList.add("bump");
      }
    });
  }

  function renderTotals() {
    const entries = cartEntries();
    document.querySelectorAll("[data-cart-total]").forEach((element) => {
      element.textContent = money(cartTotal());
    });
    document.querySelectorAll("[data-cart-count]").forEach((element) => {
      element.textContent = entries.reduce((sum, entry) => sum + entry.qty, 0) + " article(s)";
    });
  }

  function renderCart() {
    const container = document.getElementById("cart-items");
    if (!container) return;
    const entries = cartEntries();
    container.innerHTML = "";

    if (!entries.length) {
      container.innerHTML = '<div class="empty"><div class="ico">🛒</div><h3>Votre panier est vide</h3><p>Découvrez nos iPhones et ajoutez vos favoris.</p><a href="catalogue.html" class="btn btn-gold mt">Voir le catalogue</a></div>';
    } else {
      entries.forEach((entry) => {
        const product = entry.product;
        const row = document.createElement("div");
        row.className = "cart-item";
        row.innerHTML =
          '<div style="width:64px; height:64px; border-radius:10px; overflow:hidden; background:var(--dark-3);"><img src="assets/' + product.image + '" alt="" style="width:100%; height:100%; object-fit:cover;"></div>' +
          '<div><h4>' + product.name + '</h4><div class="price">' + money(product.price) + ' × ' + entry.qty + '</div></div>' +
          '<div style="display:flex; align-items:center; gap:10px;"><div class="cart-qty">' +
          '<input type="number" data-cart-qty="' + product.id + '" value="' + entry.qty + '" min="0" max="' + product.stock + '">' +
          '<button type="button" data-cart-remove="' + product.id + '" class="btn btn-sm" style="background:transparent; border:none; font-size:18px; color:var(--red); cursor:pointer;">✕</button>' +
          '</div></div>';
        container.appendChild(row);
      });
    }

    renderTotals();
  }

  function renderOrderSummary() {
    const container = document.getElementById("order-items");
    if (!container) return;
    const entries = cartEntries();
    container.innerHTML = entries.length
      ? entries.map((entry) => '<div class="summary-line"><span>' + entry.product.name + ' × ' + entry.qty + '</span><span>' + money(entry.product.price * entry.qty) + '</span></div>').join("")
      : '<div class="sub">Votre panier de démonstration est vide.</div>';
  }

  document.querySelectorAll("[data-add-cart]").forEach((form) => {
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const id = form.getAttribute("data-product-id");
      const input = form.querySelector('input[type="number"]');
      const product = productById(id);
      const qty = Math.max(1, Math.min(product ? product.stock : 99, Number(input && input.value) || 1));
      cart[id] = (Number(cart[id]) || 0) + qty;
      saveCart();
      updateBadge(true);
      showToast("Ajouté au panier (démo) : " + (product ? product.name : "produit"));
    });
  });

  document.querySelectorAll("[data-qty-btn]").forEach((button) => {
    button.addEventListener("click", () => {
      const scope = button.closest("form, .qty-row") || button.parentElement;
      const input = scope.querySelector('input[type="number"]');
      if (!input) return;
      const min = Number(input.min) || 1;
      const max = Number(input.max) || 99;
      const direction = button.getAttribute("data-dir") === "minus" ? -1 : 1;
      input.value = String(Math.max(min, Math.min(max, (Number(input.value) || min) + direction)));
    });
  });

  document.querySelectorAll("[data-cart-qty]").forEach((input) => {
    input.addEventListener("change", () => {
      const id = input.getAttribute("data-cart-qty");
      const qty = Math.max(0, Number(input.value) || 0);
      if (qty === 0) delete cart[id];
      else cart[id] = qty;
      saveCart();
      updateBadge(true);
      renderCart();
      renderOrderSummary();
    });
  });

  document.querySelectorAll("[data-cart-remove]").forEach((button) => {
    button.addEventListener("click", () => {
      delete cart[button.getAttribute("data-cart-remove")];
      saveCart();
      updateBadge(true);
      renderCart();
      renderOrderSummary();
      showToast("Article retiré du panier", "info");
    });
  });

  document.querySelectorAll("form.demo-form").forEach((form) => {
    form.addEventListener("submit", (event) => {
      if (form.hasAttribute("data-add-cart")) return;
      event.preventDefault();
      showToast("Formulaire de démonstration — aucune donnée n'est envoyée.", "info");
    });
  });

  document.querySelectorAll("[data-demo-action]").forEach((element) => {
    const eventName = element.tagName === "SELECT" ? "change" : "click";
    element.addEventListener(eventName, (event) => {
      event.preventDefault();
      showToast(element.getAttribute("data-demo-action"), "info");
    });
  });

  const toggle = document.querySelector(".menu-toggle");
  const links = document.querySelector(".nav-links");
  if (toggle && links) {
    toggle.addEventListener("click", () => links.classList.toggle("open"));
  }

  const grid = document.querySelector("[data-grid]");
  if (grid) {
    const cards = Array.from(grid.querySelectorAll(".card"));
    const filters = Array.from(document.querySelectorAll("[data-filter]"));
    const search = document.querySelector("[data-search]");
    const sort = document.querySelector("[data-sort]");
    const count = document.querySelector("[data-result-count]");
    const empty = document.getElementById("catalog-empty");
    const original = cards.slice();

    function applyFilters() {
      const values = {};
      filters.forEach((select) => { values[select.getAttribute("data-filter")] = select.value; });
      const term = ((search && search.value) || "").trim().toLowerCase();

      const visible = original.filter((card) => {
        const matchesFilters = Object.keys(values).every((key) => !values[key] || card.getAttribute("data-" + key) === values[key]);
        const matchesSearch = !term || card.getAttribute("data-name").toLowerCase().includes(term) || card.getAttribute("data-model").toLowerCase().includes(term) || card.getAttribute("data-color").toLowerCase().includes(term);
        return matchesFilters && matchesSearch;
      });

      original.forEach((card) => { card.style.display = visible.includes(card) ? "block" : "none"; });

      const mode = sort ? sort.value : "recent";
      const ordered = visible.slice();
      if (mode === "price_asc") ordered.sort((a, b) => Number(a.getAttribute("data-price")) - Number(b.getAttribute("data-price")));
      if (mode === "price_desc") ordered.sort((a, b) => Number(b.getAttribute("data-price")) - Number(a.getAttribute("data-price")));
      if (mode === "name") ordered.sort((a, b) => a.getAttribute("data-name").localeCompare(b.getAttribute("data-name")));
      ordered.forEach((card) => grid.appendChild(card));

      if (count) count.textContent = visible.length + " iPhone(s) disponible(s)";
      if (empty) empty.style.display = visible.length ? "none" : "block";
    }

    filters.forEach((select) => select.addEventListener("change", applyFilters));
    if (search) search.addEventListener("input", applyFilters);
    if (sort) sort.addEventListener("change", applyFilters);

    document.querySelectorAll("[data-reset-filters]").forEach((button) => {
      button.addEventListener("click", () => {
        filters.forEach((select) => { select.value = ""; });
        if (search) search.value = "";
        if (sort) sort.value = "recent";
        applyFilters();
      });
    });
  }

  const filterToggle = document.querySelector(".filter-toggle");
  const aside = document.querySelector(".filter-aside");
  if (filterToggle && aside) {
    filterToggle.addEventListener("click", () => aside.classList.toggle("open"));
  }

  const hero = document.querySelector(".hero");
  if (hero) {
    hero.addEventListener("mousemove", (event) => {
      const rect = hero.getBoundingClientRect();
      const x = (event.clientX - rect.left) / rect.width - 0.5;
      const y = (event.clientY - rect.top) / rect.height - 0.5;
      hero.querySelectorAll(".hero-chip").forEach((chip, index) => {
        const factor = index === 0 ? 12 : -10;
        chip.style.transform = "translate(" + (x * factor) + "px," + (y * factor) + "px)";
      });
    });
  }

  const revealItems = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    revealItems.forEach((element) => observer.observe(element));
  } else {
    revealItems.forEach((element) => element.classList.add("visible"));
  }

  updateBadge(false);
  renderTotals();
  renderCart();
  renderOrderSummary();
})();
