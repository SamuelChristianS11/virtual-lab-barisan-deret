import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# --- 1. Fungsi-Fungsi Matematika ---

def hitung_barisan_aritmatika(a, b, n_max):
    """Menghitung suku Un dan jumlah Sn untuk Barisan Aritmatika."""
    n = np.arange(1, n_max + 1)
    # Un = a + (n-1)b
    Un = a + (n - 1) * b
    # Sn = n/2 * (2a + (n-1)b)
    Sn = n / 2 * (2 * a + (n - 1) * b)
    return Un, Sn, n

def hitung_barisan_geometri(a, r, n_max):
    """Menghitung suku Un dan jumlah Sn untuk Barisan Geometri."""
    n = np.arange(1, n_max + 1)
    # Un = a * r^(n-1)
    Un = a * (r ** (n - 1))
    
    # Sn = a * (r^n - 1) / (r - 1)
    if r == 1:
        Sn = n * a
    else:
        Sn = a * (r ** n - 1) / (r - 1)
        
    # Jumlah Tak Terhingga (S_infinity)
    S_inf = None
    if abs(r) < 1:
        S_inf = a / (1 - r)
        
    return Un, Sn, n, S_inf

# --- 2. Streamlit App Layout ---

st.set_page_config(layout="wide", page_title="Virtual Lab Barisan & Deret")

st.title("🧪 Virtual Lab Barisan & Deret")
st.markdown("Eksplorasi visual tentang pertumbuhan Barisan Aritmatika dan Geometri.")

st.sidebar.header("⚙️ Parameter Barisan")

# Pilihan Jenis Barisan
jenis_barisan = st.sidebar.selectbox(
    "Pilih Jenis Barisan:",
    ("Aritmatika", "Geometri")
)

# Input Suku Pertama
a = st.sidebar.number_input("Suku Pertama (a)", value=1, step=1)

# Input Beda/Rasio
if jenis_barisan == "Aritmatika":
    b = st.sidebar.slider("Beda (b)", -5.0, 5.0, 2.0, 0.5)
    parameter_kedua = b
    nama_parameter = "Beda (b)"
else:
    r = st.sidebar.slider("Rasio (r)", -2.0, 2.0, 1.5, 0.1)
    parameter_kedua = r
    nama_parameter = "Rasio (r)"

# Input Jumlah Suku
n_max = st.sidebar.slider("Jumlah Suku yang Ditampilkan (n)", 5, 20, 10, 1)

st.markdown("---")

# --- 3. Perhitungan dan Visualisasi ---

col_vis, col_hasil = st.columns([2, 1])

with col_vis:
    st.header(f"Visualisasi Barisan {jenis_barisan}")
    
    # Perhitungan
    if jenis_barisan == "Aritmatika":
        Un, Sn, n = hitung_barisan_aritmatika(a, b, n_max)
    else:
        Un, Sn, n, S_inf = hitung_barisan_geometri(a, r, n_max)

    # Inisialisasi Plot
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

    # Plot 1: Barisan (Un)
    ax1.plot(n, Un, marker='o', linestyle='-', color='blue')
    ax1.set_title(f'Suku ke-n ($U_n$)')
    ax1.set_xlabel('Suku ke- ($n$)')
    ax1.set_ylabel('$U_n$')
    ax1.grid(True, linestyle='--', alpha=0.6)
    
    # Plot 2: Deret (Sn)
    ax2.plot(n, Sn, marker='o', linestyle='-', color='red')
    ax2.set_title(f'Jumlah Suku ke-n ($S_n$)')
    ax2.set_xlabel('Suku ke- ($n$)')
    ax2.set_ylabel('$S_n$')
    ax2.grid(True, linestyle='--', alpha=0.6)
    
    # Tambahkan garis S_infinity jika Geometri konvergen
    if jenis_barisan == "Geometri" and S_inf is not None:
        ax2.axhline(S_inf, color='green', linestyle='--', label=f'$S_\\infty$ = {S_inf:.2f}')
        ax2.legend()
        
    st.pyplot(fig) # 

with col_hasil:
    st.header("Ringkasan Hasil")
    st.markdown(f"**Jenis:** **{jenis_barisan}**")
    st.markdown(f"**a (Suku Pertama):** `{a}`")
    st.markdown(f"**{nama_parameter}:** `{parameter_kedua}`")
    st.markdown(f"**n (Suku Max):** `{n_max}`")
    
    st.markdown("---")

    # Hasil Perhitungan
    st.metric(label=f"Nilai Suku ke-{n_max} ($U_{n_max}$)", value=f"{Un[-1]:,.2f}")
    st.metric(label=f"Jumlah Deret hingga $S_{n_max}$", value=f"{Sn[-1]:,.2f}")
    
    if jenis_barisan == "Geometri" and S_inf is not None:
        st.success(f"**Deret Konvergen!**")
        st.metric(label="Jumlah Tak Terhingga ($S_{\infty}$)", value=f"{S_inf:,.2f}")
    elif jenis_barisan == "Geometri" and abs(parameter_kedua) >= 1:
        st.warning("Deret Geometri Divergen (Tidak memiliki jumlah tak terhingga)")
    
    st.markdown("---")
    
    # Tampilkan Suku-suku Awal
    st.subheader("Detail Suku Awal")
    suku_list = [f"U{i+1}: **{suku:,.2f}**" for i, suku in enumerate(Un[:5])]
    st.markdown("\n".join(suku_list))
