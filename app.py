import streamlit as st
import time
import pandas as pd

# --- Helper ----------------------------------------------------------------
def format_currency(value: int) -> str:
    return f"Rp {value:,}"


def add_to_cart(product: dict, qty: int, size: str) -> None:
    existing = next(
        (item for item in st.session_state.cart if item["id"] == product["id"] and item["size"] == size),
        None,
    )
    if existing:
        existing["qty"] += qty
    else:
        st.session_state.cart.append({
            "id": product["id"],
            "nama": product["nama"],
            "team": product["team"],
            "kategori": product["kategori"],
            "harga": product["harga"],
            "qty": qty,
            "size": size,
            "stok": product["stok"],
        })
    product["stok"] -= qty


# --- Konfigurasi Halaman ---------------------------------------------------
st.set_page_config(page_title="XXXNewbie Store", page_icon="⚽️", layout="wide")

# --- Foto dan Gambar Mudah Diganti ----------------------------------------
HERO_IMAGE_URL = "https://images.pexels.com/photos/1033875/pexels-photo-1033875.jpeg?auto=compress&cs=tinysrgb&w=1600"
DEFAULT_PRODUCT_IMAGE = "https://via.placeholder.com/400x300?text=No+Image+Available"
PRODUCT_IMAGE_URLS = [
    DEFAULT_PRODUCT_IMAGE,
    "https://images.pexels.com/photos/749251/pexels-photo-749251.jpeg?auto=compress&cs=tinysrgb&w=400",
    "https://images.pexels.com/photos/2099575/pexels-photo-2099575.jpeg?auto=compress&cs=tinysrgb&w=400",
    "https://images.pexels.com/photos/4259393/pexels-photo-4259393.jpeg?auto=compress&cs=tinysrgb&w=400",
]

if "image_sources" not in st.session_state:
    st.session_state.image_sources = {
        "hero": HERO_IMAGE_URL,
        "products": PRODUCT_IMAGE_URLS.copy(),
    }

hero_background = st.session_state.image_sources.get("hero", HERO_IMAGE_URL)

st.markdown(
    f"""
    <style>
        body {{
            background: #f8fafc;
            color: #111827;
        }}
        .stApp {{
            background: #f8fafc;
        }}
        .css-1lcbmhc, .css-1v3fvcr {{
            background: transparent;
        }}
        .stSidebar {{
            background: #ffffff;
            color: #111827;
            border-right: 1px solid #e5e7eb;
        }}
        .css-1avcm0n, .css-14xtw13 {{
            background: rgba(255, 255, 255, 0.97);
        }}
        .stButton>button {{
            background-color: #000000;
            color: white;
            border: 1px solid #000000;
            border-radius: 999px;
            padding: 0.7rem 1.5rem;
        }}
        .stButton>button:hover {{
            background-color: #111827;
            color: white;
        }}
        .stTextInput>div>div>input, .stNumberInput>div>div>input, .stSelectbox>div>div>div {{
            background: #f3f4f6;
            color: #111827;
        }}
        .css-1d391kg {{
            background: #ffffff;
            border-radius: 20px;
            border: 1px solid #e5e7eb;
            padding: 18px;
            box-shadow: 0 12px 30px rgba(15, 23, 42, 0.08);
        }}
        .big-hero {{
            background-image: linear-gradient(180deg, rgba(255,255,255,0.9), rgba(255,255,255,0.9)), url('{hero_background}');
            background-size: cover;
            background-position: center;
            border-radius: 24px;
            padding: 56px;
            margin-bottom: 32px;
        }}
        .big-hero h1 {{
            font-size: 56px;
            margin-bottom: 16px;
            letter-spacing: -1px;
        }}
        .big-hero p {{
            font-size: 20px;
            margin-bottom: 28px;
            max-width: 720px;
        }}
        .feature-card {{
            border-radius: 20px;
            padding: 18px;
            border: 1px solid #e5e7eb;
            background: #ffffff;
            box-shadow: 0 10px 25px rgba(15, 23, 42, 0.04);
            margin-bottom: 16px;
        }}
        .product-card {{
            border-radius: 20px;
            padding: 18px;
            border: 1px solid #e5e7eb;
            background: #ffffff;
            box-shadow: 0 10px 30px rgba(15, 23, 42, 0.06);
            transition: transform 0.25s ease;
        }}
        .product-card:hover {{
            transform: translateY(-6px);
        }}
        .product-card h4 {{
            margin-top: 0;
        }}
        .badge {{
            display: inline-block;
            color: #111827;
            background: #f9fafb;
            border-radius: 999px;
            padding: 6px 14px;
            font-size: 0.9rem;
            margin-right: 6px;
        }}
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class='big-hero'>
        <h1>Koleksi Jersey Football Pria</h1>
        <p>Jelajahi jersey sepak bola dengan desain garis kontemporer, bahan cepat kering, dan detail premium untuk penampilan di stadium maupun streetwear.</p>
        <a href='#catalog-button' style='color:#ffffff; background:#000000; padding:14px 30px; border-radius:999px; text-decoration:none;'>Telusuri Koleksi</a>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- Data Produk Jersey ---------------------------------------------------
if "products" not in st.session_state:
    st.session_state.products = [
        {
            "id": 1,
            "nama": "Jersey Home Mancester United",
            "team": " Mancester United",
            "kategori": "Home Kit",
            "harga": 299000,
            "modal": 150000,
            "stok": 12,
            "sizes": ["S", "M", "L", "XL"],
            "image": PRODUCT_IMAGE_URLS[0],
        },
        {
            "id": 2,
            "nama": "Jersey Away Mancester United",
            "team": "Red Devils",
            "kategori": "Away Kit",
            "harga": 319000,
            "modal": 170000,
            "stok": 8,
            "sizes": ["S", "M", "L", "XL"],
            "image": PRODUCT_IMAGE_URLS[1],
        },
        {
            "id": 3,
            "nama": "Jersey Third Mancester United",
            "team": "Man Utd ",
            "kategori": "Third Kit",
            "harga": 279000,
            "modal": 140000,
            "stok": 15,
            "sizes": ["S", "M", "L", "XL"],
            "image": PRODUCT_IMAGE_URLS[2],
        },
        {
            "id": 4,
            "nama": "Jersey Retro Classic United",
            "team": "United",
            "kategori": "Retro",
            "harga": 349000,
            "modal": 190000,
            "stok": 6,
            "sizes": ["S", "M", "L", "XL"],
            "image": PRODUCT_IMAGE_URLS[3],
        },
    ]

if "cart" not in st.session_state:
    st.session_state.cart = []

if "order_status" not in st.session_state:
    st.session_state.order_status = None

if "promo_applied" not in st.session_state:
    st.session_state.promo_applied = False

# --- Sidebar Menu ---------------------------------------------------------
st.sidebar.title("Jersey Shop")
cart_count = sum(item["qty"] for item in st.session_state.cart)
cart_total = sum(item["qty"] * item["harga"] for item in st.session_state.cart)
st.sidebar.markdown(f"**Keranjang:** {cart_count} item")
if cart_count > 0:
    st.sidebar.write(f"Total sementara: {format_currency(cart_total)}")
    if st.sidebar.button("Kosongkan Keranjang"):
        st.session_state.cart = []
        st.sidebar.success("Keranjang dikosongkan.")

    with st.sidebar.expander("Ringkasan Keranjang", expanded=True):
        for item in st.session_state.cart:
            st.write(f"- {item['nama']} ({item['size']}) x{item['qty']} = {format_currency(item['harga'] * item['qty'])}")
        st.markdown(f"**Total:** {format_currency(cart_total)}")

with st.sidebar.expander("Atur Foto", expanded=True):
    hero_image_url = st.text_input(
        "URL Hero Image:",
        value=st.session_state.image_sources["hero"],
        key="hero_image_url",
    )
    st.session_state.image_sources["hero"] = hero_image_url or HERO_IMAGE_URL

    for product in st.session_state.products:
        url_key = f"product_image_url_{product['id']}"
        uploaded_key = f"upload_image_{product['id']}"

        product_url = st.text_input(
            f"URL Gambar {product['nama']}",
            value=st.session_state.image_sources["products"][product["id"] - 1],
            key=url_key,
        )
        uploaded_file = st.file_uploader(
            f"Unggah Gambar {product['nama']}",
            type=["png", "jpg", "jpeg"],
            key=uploaded_key,
        )

        if uploaded_file is not None:
            st.image(uploaded_file, caption=f"Preview {product['nama']}", width=400)
            st.session_state.image_sources["products"][product["id"] - 1] = uploaded_file
        else:
            st.session_state.image_sources["products"][product["id"] - 1] = product_url or DEFAULT_PRODUCT_IMAGE

menu = st.sidebar.radio(
    "Pilih Menu:",
    ["1. Beranda", "2. Keranjang & Checkout", "3. Analitik Bisnis"]
)

st.sidebar.markdown("---")

# --- Menu 1: Beranda ------------------------------------------------------
if menu == "1. Beranda":
    st.title("🏟️ Koleksi Jersey Pria Terbaru")
    st.write("Pilihan jersey sepak bola resmi dengan desain streetwear, material breathable, dan sentuhan modern.")

    category_filter = st.radio(
        "Filter Kategori:",
        ["Semua", "Home Kit", "Away Kit", "Third Kit", "Retro"],
        horizontal=True,
    )
    search_query = st.text_input("Cari jersey atau tim favoritmu...")
    sort_option = st.selectbox("Sortir Produk", ["Default", "Harga Terendah", "Harga Tertinggi"])

    filtered_products = st.session_state.products
    if search_query:
        filtered_products = [
            product
            for product in filtered_products
            if search_query.lower() in product["nama"].lower()
            or search_query.lower() in product["team"].lower()
        ]
    if category_filter != "Semua":
        filtered_products = [product for product in filtered_products if product["kategori"] == category_filter]

    if sort_option == "Harga Terendah":
        filtered_products = sorted(filtered_products, key=lambda product: product["harga"])
    elif sort_option == "Harga Tertinggi":
        filtered_products = sorted(filtered_products, key=lambda product: product["harga"], reverse=True)

    if not filtered_products:
        st.warning("Tidak ada jersey yang cocok dengan pencarianmu.")
    else:
        st.markdown("<div id='catalog-button'></div>", unsafe_allow_html=True)
        st.markdown("### Koleksi Populer")
        for product in filtered_products:
            st.markdown("<div class='product-card'>", unsafe_allow_html=True)
            cols = st.columns([1, 2])
            with cols[0]:
                image_key = f"upload_image_{product['id']}"
                custom_image = st.session_state.get(image_key)
                if custom_image is not None:
                    st.image(custom_image, width=400)
                else:
                    product_image = st.session_state.image_sources["products"][product["id"] - 1]
                    st.image(product_image or DEFAULT_PRODUCT_IMAGE, width=400)
            with cols[1]:
                st.markdown(f"#### {product['nama']}")
                st.write(f"<span class='badge'>{product['team']}</span><span class='badge'>{product['kategori']}</span>", unsafe_allow_html=True)
                st.write(f"**Harga:** {format_currency(product['harga'])}")
                st.write(f"**Stok Tersisa:** {product['stok']}")
                st.write(f"**Ukuran:** {', '.join(product['sizes'])}")
                selected_size = st.selectbox(
                    "Pilih Ukuran:",
                    product["sizes"],
                    key=f"size_{product['id']}",
                )
                qty = st.number_input(
                    "Jumlah:",
                    min_value=1,
                    max_value=product["stok"],
                    value=1,
                    step=1,
                    key=f"qty_{product['id']}",
                )
                if product["stok"] == 0:
                    st.error("Stok Habis")
                else:
                    if st.button(f"Tambah ke Keranjang - {product['team']}", key=f"add_{product['id']}"):
                        if product["stok"] >= qty:
                            add_to_cart(product, qty, selected_size)
                            st.success(f"{qty} x {product['nama']} ({selected_size}) berhasil ditambahkan ke keranjang.")
                        else:
                            st.error("Stok tidak cukup untuk menambahkan jumlah tersebut.")
            st.markdown("</div>", unsafe_allow_html=True)
            st.markdown("---")

# --- Menu 2: Keranjang & Checkout -----------------------------------------
elif menu == "2. Keranjang & Checkout":
    st.title("🛒 Keranjang Belanja")
    st.write("Review pesananmu sebelum checkout. Isi data pengiriman agar pesanan lebih jelas.")

    if not st.session_state.cart:
        st.warning("Keranjangmu masih kosong. Tambahkan jersey di menu katalog terlebih dahulu.")
    else:
        customer_name = st.text_input("Nama Penerima:", value=st.session_state.get("customer_name", ""))
        customer_email = st.text_input("Email:", value=st.session_state.get("customer_email", ""))
        customer_phone = st.text_input("No. HP:", value=st.session_state.get("customer_phone", ""))
        customer_address = st.text_area("Alamat Pengiriman:", value=st.session_state.get("customer_address", ""))

        st.session_state.customer_name = customer_name
        st.session_state.customer_email = customer_email
        st.session_state.customer_phone = customer_phone
        st.session_state.customer_address = customer_address

        st.markdown("### Ringkasan Pesanan")
        cart_df = pd.DataFrame(
            [
                {
                    "Nama": item["nama"],
                    "Ukuran": item["size"],
                    "Tim": item["team"],
                    "Kategori": item["kategori"],
                    "Harga": format_currency(item["harga"]),
                    "Jumlah": item["qty"],
                    "Subtotal": format_currency(item["harga"] * item["qty"]),
                }
                for item in st.session_state.cart
            ]
        )
        st.table(cart_df)

        subtotal = sum(item["harga"] * item["qty"] for item in st.session_state.cart)
        shipping = 25000
        payment_method = st.selectbox(
            "Metode Pembayaran:",
            ["Pilih Metode", "COD", "Transfer Bank", "E-Wallet"],
        )
        promo_code = st.text_input("Kode Promo (contoh: GOAL10)")
        discount = 0
        if promo_code.upper() == "GOAL10" and not st.session_state.promo_applied:
            discount = int(subtotal * 0.1)
            st.session_state.promo_applied = True
            st.success("Kode promo GOAL10 berhasil diterapkan. Kamu mendapat diskon 10%!")
        elif promo_code and st.session_state.promo_applied:
            st.info("Promo telah diterapkan sebelumnya.")

        total = subtotal - discount + shipping

        st.markdown("### Detail Pembayaran")
        cols = st.columns(2)
        with cols[0]:
            st.write(f"**Subtotal:** {format_currency(subtotal)}")
            st.write(f"**Diskon:** {format_currency(discount)}")
            st.write(f"**Biaya Pengiriman:** {format_currency(shipping)}")
            st.write(f"**Metode Pembayaran:** {payment_method}")
        with cols[1]:
            st.metric("Jumlah Item", sum(item["qty"] for item in st.session_state.cart))
            st.metric("Total Bayar", format_currency(total))

        if not customer_name or not customer_email or not customer_phone or not customer_address:
            st.warning("Lengkapi informasi pengiriman sebelum checkout.")
        elif payment_method == "Pilih Metode":
            st.warning("Pilih metode pembayaran sebelum checkout.")
        else:
            if st.button("🚀 Bayar Sekarang"):
                st.session_state.order_status = "paid"
                st.session_state.payment_method = payment_method

        with st.expander("Info Pengiriman"):
            st.write("Pastikan nama dan alamat sudah benar agar pesanan jersey sampai ke tujuan.")
            st.write("Estimasi kirim: 1-3 hari kerja. Ongkos kirim flat Rp 25.000.")
            st.write("Kode promo hanya berlaku sekali per sesi.")
            if payment_method != "Pilih Metode":
                if payment_method == "COD":
                    st.write("Bayar di tempat saat kurir datang.")
                elif payment_method == "Transfer Bank":
                    st.write("Gunakan nominal total untuk transfer ke rekening kami.")
                    st.write("Rekening: 123-456-789 (Bank Mu)")
                elif payment_method == "E-Wallet":
                    st.write("Bayar lewat e-wallet favoritmu dengan nomor penerima yang tersedia.")
                    st.write("E-Wallet: 0812-3456-7890")

    if st.session_state.order_status == "paid":
        st.markdown("### ✅ Pembayaran Berhasil")
        st.success("Terima kasih! Pembayaran kamu berhasil diterima.")
        st.write(f"Metode pembayaran: {st.session_state.payment_method}")
        st.write(f"Total bayar: {format_currency(total)}")
        st.balloons()
        st.info("Pesanan sedang diproses dan akan dikirim ke alamat yang kamu isi.")
        st.session_state.cart = []
        st.session_state.order_status = None
        st.session_state.promo_applied = False

# --- Menu 3: Analitik Bisnis ----------------------------------------------
elif menu == "3. Analitik Bisnis":
    st.title("📊 Analitik Bisnis Jersey Football")
    st.write("Pantau margin, stok, dan titik impas untuk usaha jersey football-mu.")

    biaya_sewa = st.number_input("Biaya Sewa / Operasional per Bulan:", value=2000000)
    biaya_marketing = st.number_input("Biaya Pemasaran per Bulan:", value=1200000)
    biaya_gaji = st.number_input("Biaya Gaji Tim per Bulan:", value=2500000)
    total_fixed_cost = biaya_sewa + biaya_marketing + biaya_gaji

    st.metric("Total Biaya Tetap", format_currency(total_fixed_cost))

    selected_names = [product["nama"] for product in st.session_state.products]
    selected_name = st.selectbox("Pilih Jersey untuk Analisis:", selected_names)
    selected_product = next(product for product in st.session_state.products if product["nama"] == selected_name)

    margin_unit = selected_product["harga"] - selected_product["modal"]
    bep_unit = total_fixed_cost / margin_unit if margin_unit > 0 else 0
    expected_profit = (selected_product["harga"] - selected_product["modal"]) * selected_product["stok"]

    st.write(f"- Harga Jual: {format_currency(selected_product['harga'])}")
    st.write(f"- Biaya Modal: {format_currency(selected_product['modal'])}")
    st.write(f"- Margin per Unit: {format_currency(margin_unit)}")

    if margin_unit > 0:
        st.metric("Break Even Point (Unit)", f"{int(bep_unit) + 1} unit")
        st.metric("Estimasi Pendapatan untuk BEP", format_currency(int(bep_unit + 1) * selected_product["harga"]))
    else:
        st.warning("Margin tidak cukup tinggi untuk menghitung titik impas.")

    st.markdown("---")
    st.subheader("Ringkasan Stok & Potensi Keuntungan")
    st.write(f"Stok tersisa untuk {selected_product['nama']}: {selected_product['stok']} unit")
    st.write(f"Estimasi keuntungan jika semua stok terjual: {format_currency(expected_profit)}")
    st.success("Gunakan informasi ini untuk menentukan strategi promo dan stok jersey.")
