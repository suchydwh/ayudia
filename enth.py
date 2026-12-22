import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Es Teh Djaya")

# Latar belakang pink
st.markdown("""
<style>
    .stApp { background-color: #ffd6e7; }
    header[data-testid="stHeader"] { background: transparent; }

    /* Nama dan NIM: merah burgundy */
    [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {
        color: #800020 !important; opacity: 1; font-weight: bold;
    }

    /* Tabel keranjang: cream */
    [data-testid="stTable"] table,
    [data-testid="stTable"] th,
    [data-testid="stTable"] td {
        background-color: #fff5dc !important;
    }

    /* Kotak daftar harga dan pilih pesanan: cream */
    [data-testid="stExpander"] details,
    [data-testid="stVerticalBlockBorderWrapper"]:has(.penanda-pesanan):not(:has([data-testid="stExpander"])),
    [data-testid="stVerticalBlock"]:has(.penanda-pesanan):not(:has([data-testid="stExpander"])) {
        background-color: #fff5dc;
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)

HARGA = {
    "Es Teh": {"Teh Solo": 5000, "Teh Rosela": 7000, "Teh Telang": 7000,
               "Teh Hijau": 5000, "Teh Susu": 8000}
}


def rupiah(angka):
    return f"Rp{angka:,}".replace(",", ".")


def kasir(total):
    kode = """
    <style>
        body { margin: 0; font-family: Arial, sans-serif; }
        input, button { font: inherit; padding: 8px; margin: 4px 0; }
    </style>
    <label>Uang dibayar (Rp) <input id="bayar" type="number" min="0" step="1000"></label>
    <button id="btn">Bayar</button>
    <p id="info" style="font-weight:bold; color:#800020"></p>
    <script>
        const total = __TOTAL__;
        const rupiah = (n) => "Rp" + n.toLocaleString("id-ID");
        const halaman = window.parent.document;  // halaman utama Streamlit

        function tempel(teks, gaya) {
            const el = halaman.createElement("div");
            el.textContent = teks;
            el.style.cssText = "position:fixed; z-index:1000000; pointer-events:none;" + gaya;
            halaman.body.appendChild(el);
            return el;
        }

        // Pesan meluncur turun dari atas, lalu naik lagi
        function pesan(teks, latar, warna) {
            halaman.getElementById("pesan-bayar")?.remove();
            const el = tempel(teks, "top:20px; left:5%; width:90%; box-sizing:border-box;" +
                "padding:16px; border-radius:12px; text-align:center; font:bold 18px Arial;" +
                "background:" + latar + "; color:" + warna);
            el.id = "pesan-bayar";
            el.animate([
                { transform: "translateY(-150px)" },
                { transform: "translateY(0)", offset: 0.12 },
                { transform: "translateY(0)", offset: 0.88 },
                { transform: "translateY(-150px)" }
            ], { duration: 4000, fill: "forwards" });
            setTimeout(() => el.remove(), 4000);
        }

        // Emoji jatuh dari atas layar sampai bawah
        function hujan(emoji) {
            for (let i = 0; i < 30; i++) {
                const el = tempel(emoji[i % emoji.length],
                    "top:-50px; font-size:30px; left:" + Math.random() * 95 + "%");
                el.animate(
                    [{ transform: "translateY(0)" }, { transform: "translateY(110vh) rotate(360deg)" }],
                    { duration: 2500, delay: Math.random() * 1000, fill: "forwards" });
                setTimeout(() => el.remove(), 3600);
            }
        }

        document.getElementById("btn").onclick = () => {
            const selisih = Number(document.getElementById("bayar").value) - total;
            document.getElementById("info").textContent = selisih >= 0
                ? "Kembalian: " + rupiah(selisih)
                : "Uang kurang: " + rupiah(-selisih);
            if (selisih >= 0) {
                pesan("😄 Pembayaran berhasil, terima kasih!", "#d9f5e3", "#14633a");
                hujan(["🥰", "🙏🏻"]);
            } else {
                pesan("😢 Uang kamu kurang", "#fde2e2", "#9b1c1c");
                hujan(["💁🏻‍♀️", "💸"]);
            }
        };
    </script>
    """
    components.html(kode.replace("__TOTAL__", str(total)), height=110)

def reaksi_hapus():
    components.html("""
    <script>
        const halaman = window.parent.document;
        const emoji = ["🤩", "🚀"];
        for (let i = 0; i < 30; i++) {
            const el = halaman.createElement("div");
            el.textContent = emoji[i % 2];
            el.style.cssText = "position:fixed; top:-50px; font-size:30px; z-index:1000000;" +
                "pointer-events:none; left:" + Math.random() * 95 + "%";
            halaman.body.appendChild(el);
            el.animate(
                [{ transform: "translateY(0)" }, { transform: "translateY(110vh)" }],
                { duration: 2500, delay: Math.random() * 1000 });
        }
    </script>
    """, height=0)


if "keranjang" not in st.session_state:
    st.session_state.keranjang = []

st.title("Es Teh Djaya 🍹")
st.caption("Ayudia Pratami | 26111038")

if st.session_state.pop("baru_dihapus", False):
    st.toast("Keranjang berhasil dikosongkan", icon="🤩")
    reaksi_hapus()

with st.expander("Lihat daftar harga", expanded=True):
    for nama_kategori, daftar in HARGA.items():
        st.write(f"**{nama_kategori}**")
        for nama, harga in daftar.items():
            st.write(f"{nama}: {rupiah(harga)}")

with st.container(border=True):
    st.markdown('<span class="penanda-pesanan"></span>', unsafe_allow_html=True)
    st.subheader("Pilih pesanan")
    kategori = st.selectbox("Kategori", list(HARGA))
    kiri, kanan = st.columns([3, 1])
    item = kiri.selectbox("Menu", list(HARGA[kategori]))
    jumlah = kanan.number_input("Jumlah", min_value=1, max_value=20, value=1)
    if st.button("Tambah ke keranjang", type="primary"):
        st.session_state.keranjang.append(
            {"Menu": item, "Jumlah": jumlah, "Subtotal": HARGA[kategori][item] * jumlah}
        )

st.subheader("Keranjang")
if not st.session_state.keranjang:
    st.info("Keranjang masih kosong.")
else:
    total = sum(p["Subtotal"] for p in st.session_state.keranjang)
    st.table(st.session_state.keranjang)
    st.metric("Total", rupiah(total))
    kasir(total)

    if st.button("Kosongkan keranjang"):
        st.session_state.keranjang = []
        st.session_state.baru_dihapus = True
        st.rerun()