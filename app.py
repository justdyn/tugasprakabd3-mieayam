import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from PIL import Image
import os

# Page configuration
st.set_page_config(
    page_title="Dashboard Analitik Mie Ayam",
    page_icon="🍜",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #FF6B35;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #4A4A4A;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #F5F5F5;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Title and Header
st.markdown('<h1 class="main-header">🍜 Dashboard Analitik Mie Ayam</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Platform Analisis Data dan Visualisasi Komprehensif</p>', unsafe_allow_html=True)

# Generate sample data (moved earlier for dropdown access)
@st.cache_data
def generate_data():
    """Generate comprehensive chicken noodles dataset"""
    
    # Sales by Region Data
    regions = ['Jakarta', 'Bandung', 'Surabaya', 'Yogyakarta', 'Medan', 'Bali', 'Makassar']
    sales_data = pd.DataFrame({
        'Region': regions,
        'Penjualan (Juta IDR)': [450, 320, 380, 280, 250, 420, 190],
        'Pesanan': [12500, 8900, 10500, 7800, 6900, 11800, 5200],
        'Rating_Rata': [4.5, 4.3, 4.6, 4.4, 4.2, 4.7, 4.1]
    })
    
    # Ingredient Distribution Data
    ingredients = ['Ayam', 'Mie', 'Kaldu', 'Sayuran', 'Bumbu', 'Telur', 'Kecap']
    ingredient_data = pd.DataFrame({
        'Bahan_Baku': ingredients,
        'Persentase': [25, 30, 15, 12, 8, 5, 5],
        'Persentase_Biaya': [35, 20, 10, 8, 12, 8, 7]
    })
    
    # Time Series Data (Monthly sales over 12 months)
    months = pd.date_range('2023-01-01', periods=12, freq='M')
    time_series_data = pd.DataFrame({
        'Bulan': months,
        'Penjualan': [320, 350, 380, 420, 450, 480, 520, 500, 480, 460, 440, 470],
        'Pesanan': [8500, 9200, 9800, 10500, 11200, 11800, 12500, 12200, 11800, 11500, 11000, 11300],
        'Pendapatan': [320, 350, 380, 420, 450, 480, 520, 500, 480, 460, 440, 470]
    })
    
    # Popular Toppings Data
    toppings = ['Daun Bawang', 'Bawang Goreng', 'Minyak Cabai', 'Kecap Manis', 'Jeruk Nipis']
    toppings_data = pd.DataFrame({
        'Pelengkap': toppings,
        'Jumlah_Penggunaan': [9500, 8200, 6800, 7500, 6000],
        'Tingkat_Preferensi': [95, 82, 68, 75, 60]
    })
    
    # Regional Map Data (simplified coordinates for Indonesia)
    map_data = pd.DataFrame({
        'Kota': ['Jakarta', 'Bandung', 'Surabaya', 'Yogyakarta', 'Medan', 'Bali', 'Makassar'],
        'Lat': [-6.2088, -6.9175, -7.2575, -7.7956, 3.5952, -8.4095, -5.1477],
        'Lon': [106.8456, 107.6191, 112.7521, 110.3695, 98.6722, 115.1889, 119.4327],
        'Penjualan': [450, 320, 380, 280, 250, 420, 190]
    })
    
    return sales_data, ingredient_data, time_series_data, toppings_data, map_data

# Load data
sales_data, ingredient_data, time_series_data, toppings_data, map_data = generate_data()

# Sidebar for navigation
st.sidebar.header("📋 Navigasi")
st.sidebar.markdown("Pilih jenis visualisasi dari dropdown di bawah ini:")

# Main dropdown for visualization selection (with Home option)
visualization_options = {
    "🏠 Beranda / Dashboard Overview": "home",
    "Distribusi Penjualan per Wilayah (Pie Chart)": "pie_sales",
    "Performa Penjualan Regional (Bar Chart)": "bar_sales",
    "Tren Penjualan Bulanan (Line Chart)": "line_trend",
    "Analisis Biaya Bahan Baku (Area Chart)": "area_ingredients",
    "Peta Penjualan per Kota (Visualisasi Peta)": "map_sales"
}

selected_viz = st.sidebar.selectbox(
    "🎯 Pilih Jenis Visualisasi",
    options=list(visualization_options.keys()),
    index=0
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 📈 Statistik Cepat")
st.sidebar.metric("Total Penjualan", "2.59M IDR")
st.sidebar.metric("Total Pesanan", "65.600")
st.sidebar.metric("Rating Rata-rata", "4.4 ⭐")

# Get the visualization key
viz_key = visualization_options[selected_viz]

# Load and display image with detailed explanation (only show on Home)
if viz_key == "home":
    try:
        image_path = "mieayam.jpg"
        if os.path.exists(image_path):
            image = Image.open(image_path)
            
            # Image Section with Title and Description
            st.markdown("### 🍜 Mie Ayam - Hidangan Khas Indonesia")
            st.image(image, caption="Mie Ayam broo", use_container_width=False, width=290)
            
            # Detailed Image Explanation
            st.markdown("""
            #### 📝 Deskripsi dan Penjelasan Gambar
            
            **Judul:** Mie Ayam 
            
            **Deskripsi Lengkap:**
            
            Gambar di atas menampilkan seporsi **Mie Ayam** yang disajikan dengan apik dalam mangkuk putih bulat. 
            Hidangan ini merupakan salah satu kuliner ikonik Indonesia yang sangat populer di seluruh Nusantara.
            
            **Komponen Utama Hidangan:**
            
            1. **Mie Kuning (Noodles):** 
               - Mie telur yang berwarna kuning keemasan, berbentuk bergelombang
               - Terendam dalam kuah kaldu yang bening berwarna coklat keemasan
               - Tekstur kenyal dan lembut, memberikan sensasi mengenyangkan
            
            2. **Ayam Suwir (Shredded Chicken):**
               - Potongan ayam yang disuwir dengan sempurna
               - Berwarna coklat kemerahan, menunjukkan proses pemasakan yang matang
               - Beberapa bagian terlihat sedikit krispi dan karamelisasi
               - Memberikan cita rasa gurih dan kaya protein
            
            3. **Kuah Kaldu (Broth):**
               - Kaldu bening berwarna coklat keemasan
               - Terbuat dari rebusan tulang ayam dan rempah-rempah
               - Memberikan rasa umami yang khas dan hangat
            
            4. **Pelengkap dan Bumbu (Garnishes & Condiments):**
               - **Daun Bawang (Green Onions):** Dihiris halus, memberikan kesegaran dan aroma
               - **Bawang Putih:** Potongan kecil yang memberikan aroma harum
               - **Bumbu Tambahan:** Kemungkinan terdapat kecap manis, minyak wijen, dan bumbu rahasia lainnya
            
            5. **Alat Makan (Utensils):**
               - Sendok logam dengan gagang gelap untuk menikmati kuah
               - Sumpit hijau terang untuk mengambil mie dan ayam
               - Menunjukkan cara tradisional menikmati hidangan ini
            
            **Nilai Budaya dan Nutrisi:**
            - Mie Ayam merupakan hidangan yang mudah ditemukan di warung kaki lima hingga restoran
            - Mengandung karbohidrat (dari mie), protein (dari ayam), dan berbagai vitamin dari sayuran
            - Merupakan comfort food bagi banyak orang Indonesia
            - Mencerminkan keragaman kuliner Nusantara yang kaya akan rempah dan cita rasa


            """)
            
        else:
            st.warning("File gambar 'mieayam.jpg' tidak ditemukan. Pastikan gambar berada di direktori yang sama.")
    except Exception as e:
        st.error(f"Error saat memuat gambar: {str(e)}")

    # Description
    st.markdown("""
    ### 📊 Tentang Dashboard Ini

    Dashboard interaktif ini menyediakan analitik komprehensif tentang data mie ayam, 
    termasuk performa penjualan, distribusi bahan baku, preferensi regional, dan tren temporal. 
    Gunakan menu dropdown di bawah untuk menjelajahi berbagai visualisasi dan mendapatkan wawasan 
    tentang berbagai aspek konsumsi dan produksi mie ayam.

    **Fitur Utama:**
    - 📈 Berbagai jenis visualisasi (Pie Chart, Bar Chart, Line Chart, Area Chart, Map)
    - 🗺️ Analisis distribusi regional
    - 📅 Analisis time series
    - 🥘 Wawasan komposisi bahan baku
    - 💰 Metrik performa penjualan
    """)

# Main content area (only show subheader if not home)
if viz_key != "home":
    st.subheader(f"📊 {selected_viz}")

# Visualization logic
if viz_key == "pie_sales":
    st.markdown("""
    **Analisis:** Pie chart ini menunjukkan distribusi penjualan mie ayam di berbagai wilayah di Indonesia. 
    Jakarta memimpin dengan volume penjualan tertinggi, diikuti oleh Bali dan Surabaya. Visualisasi ini membantu 
    mengidentifikasi konsentrasi pasar dan peluang ekspansi potensial.
    """)
    
    fig = px.pie(
        sales_data,
        values='Penjualan (Juta IDR)',
        names='Region',
        title='Distribusi Penjualan per Wilayah',
        color_discrete_sequence=px.colors.qualitative.Set3,
        hole=0.4
    )
    fig.update_traces(textposition='inside', textinfo='percent+label')
    fig.update_layout(
        height=500,
        showlegend=True,
        font=dict(size=12)
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Additional metrics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Wilayah Teratas", sales_data.loc[sales_data['Penjualan (Juta IDR)'].idxmax(), 'Region'])
    with col2:
        st.metric("Penjualan Tertinggi", f"{sales_data['Penjualan (Juta IDR)'].max()}Jt IDR")
    with col3:
        st.metric("Market Share (Top 3)", f"{sales_data.nlargest(3, 'Penjualan (Juta IDR)')['Penjualan (Juta IDR)'].sum() / sales_data['Penjualan (Juta IDR)'].sum() * 100:.1f}%")

elif viz_key == "bar_sales":
    st.markdown("""
    **Analisis:** Bar chart ini membandingkan performa penjualan, volume pesanan, dan rating rata-rata di berbagai wilayah. 
    Ini memberikan pandangan komprehensif tentang performa regional, membantu mengidentifikasi area mana yang memiliki 
    kehadiran pasar terkuat dan tingkat kepuasan pelanggan tertinggi.
    """)
    
    # Create grouped bar chart
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        name='Penjualan (Juta IDR)',
        x=sales_data['Region'],
        y=sales_data['Penjualan (Juta IDR)'],
        marker_color='#FF6B35',
        text=sales_data['Penjualan (Juta IDR)'],
        textposition='auto',
    ))
    
    fig.add_trace(go.Bar(
        name='Pesanan',
        x=sales_data['Region'],
        y=sales_data['Pesanan'] / 100,  # Scale for better visualization
        marker_color='#4ECDC4',
        text=sales_data['Pesanan'],
        textposition='auto',
    ))
    
    fig.update_layout(
        title='Perbandingan Performa Penjualan Regional',
        xaxis_title='Wilayah',
        yaxis_title='Nilai',
        barmode='group',
        height=500,
        hovermode='x unified',
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Show data table
    with st.expander("📋 Lihat Data Detail"):
        st.dataframe(sales_data, use_container_width=True)

elif viz_key == "line_trend":
    st.markdown("""
    **Analisis:** Line chart ini menampilkan tren penjualan bulanan selama periode 12 bulan. Visualisasi ini mengungkapkan 
    pola musiman, tren pertumbuhan, dan perilaku siklis potensial dalam konsumsi mie ayam. 
    Memahami tren ini sangat penting untuk perencanaan inventori dan strategi pemasaran.
    """)
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=time_series_data['Bulan'],
        y=time_series_data['Penjualan'],
        mode='lines+markers',
        name='Penjualan (Juta IDR)',
        line=dict(color='#FF6B35', width=3),
        marker=dict(size=8),
        fill='tonexty',
        fillcolor='rgba(255, 107, 53, 0.1)'
    ))
    
    fig.add_trace(go.Scatter(
        x=time_series_data['Bulan'],
        y=time_series_data['Pesanan'] / 25,  # Scaled for comparison
        mode='lines+markers',
        name='Pesanan (skala)',
        line=dict(color='#4ECDC4', width=3, dash='dash'),
        marker=dict(size=8)
    ))
    
    fig.update_layout(
        title='Tren Penjualan dan Pesanan Bulanan (12 Bulan)',
        xaxis_title='Bulan',
        yaxis_title='Nilai',
        height=500,
        hovermode='x unified',
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        xaxis=dict(tickformat='%b %Y')
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Trend analysis
    col1, col2, col3 = st.columns(3)
    growth_rate = ((time_series_data['Penjualan'].iloc[-1] - time_series_data['Penjualan'].iloc[0]) / time_series_data['Penjualan'].iloc[0]) * 100
    with col1:
        st.metric("Tingkat Pertumbuhan", f"{growth_rate:.1f}%")
    with col2:
        peak_month = time_series_data.loc[time_series_data['Penjualan'].idxmax(), 'Bulan']
        month_names = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 
                      'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember']
        if isinstance(peak_month, pd.Timestamp):
            st.metric("Bulan Puncak", f"{month_names[peak_month.month - 1]} {peak_month.year}")
        else:
            st.metric("Bulan Puncak", str(peak_month))
    with col3:
        st.metric("Rata-rata Penjualan Bulanan", f"{time_series_data['Penjualan'].mean():.0f}Jt IDR")

elif viz_key == "area_ingredients":
    st.markdown("""
    **Analisis:** Area chart ini membandingkan distribusi persentase bahan baku versus kontribusi biayanya. 
    Ini membantu mengidentifikasi peluang optimasi biaya dengan menunjukkan bahan baku mana yang mengonsumsi 
    anggaran yang tidak proporsional relatif terhadap persentase penggunaannya.
    """)
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=ingredient_data['Bahan_Baku'],
        y=ingredient_data['Persentase'],
        mode='lines+markers',
        name='Persentase Penggunaan',
        fill='tozeroy',
        line=dict(color='#FF6B35', width=3),
        marker=dict(size=10),
        fillcolor='rgba(255, 107, 53, 0.3)'
    ))
    
    fig.add_trace(go.Scatter(
        x=ingredient_data['Bahan_Baku'],
        y=ingredient_data['Persentase_Biaya'],
        mode='lines+markers',
        name='Persentase Biaya',
        fill='tozeroy',
        line=dict(color='#4ECDC4', width=3),
        marker=dict(size=10),
        fillcolor='rgba(78, 205, 196, 0.3)'
    ))
    
    fig.update_layout(
        title='Distribusi Penggunaan vs Biaya Bahan Baku',
        xaxis_title='Bahan Baku',
        yaxis_title='Persentase (%)',
        height=500,
        hovermode='x unified',
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Cost efficiency analysis
    ingredient_data['Efisiensi_Biaya'] = ingredient_data['Persentase'] / ingredient_data['Persentase_Biaya']
    st.markdown("#### 💡 Wawasan Efisiensi Biaya")
    display_df = ingredient_data[['Bahan_Baku', 'Persentase', 'Persentase_Biaya', 'Efisiensi_Biaya']].copy()
    display_df.columns = ['Bahan Baku', 'Persentase Penggunaan', 'Persentase Biaya', 'Efisiensi Biaya']
    st.dataframe(display_df.round(2), use_container_width=True)

elif viz_key == "map_sales":
    st.markdown("""
    **Analisis:** Visualisasi peta ini menunjukkan distribusi geografis penjualan mie ayam di berbagai 
    kota besar di Indonesia. Ukuran setiap marker mewakili volume penjualan, memberikan perspektif spasial 
    tentang penetrasi pasar dan performa regional.
    """)
    
    fig = px.scatter_mapbox(
        map_data,
        lat='Lat',
        lon='Lon',
        size='Penjualan',
        hover_name='Kota',
        hover_data={'Penjualan': True, 'Lat': False, 'Lon': False},
        color='Penjualan',
        size_max=30,
        zoom=4.5,
        center=dict(lat=-2.5, lon=118),
        mapbox_style='open-street-map',
        title='Peta Distribusi Penjualan - Mie Ayam',
        color_continuous_scale='Oranges'
    )
    
    fig.update_layout(height=600, margin=dict(l=0, r=0, t=30, b=0))
    st.plotly_chart(fig, use_container_width=True)
    
    # Regional insights
    st.markdown("#### 🗺️ Wawasan Regional")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Kota yang Dicakup", len(map_data))
        st.metric("Total Penjualan", f"{map_data['Penjualan'].sum()}Jt IDR")
    with col2:
        st.metric("Rata-rata Penjualan per Kota", f"{map_data['Penjualan'].mean():.0f}Jt IDR")
        st.metric("Jangkauan Geografis", "7 Kota Besar")

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: #666; padding: 20px;'>
    <p>📊 <strong>Dashboard Analitik Mie Ayam</strong> | Dibuat dengan Streamlit & Plotly</p>
    <p>Platform Data Science & Visualisasi | Versi 1.0</p>
</div>
""", unsafe_allow_html=True)

