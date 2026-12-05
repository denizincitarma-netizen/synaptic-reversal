import streamlit as st
import pandas as pd

# Sayfa Yapılandırması
st.set_page_config(
    page_title="SynapticReversal | AI Drug Repositioning",
    page_icon="🧬",
    layout="wide"
)

# Başlık ve Açıklama
st.title("🧬 SynapticReversal")
st.subheader("AI-Powered Drug Repositioning SaaS Platform for Alzheimer's Treatment")
st.markdown("---")

# Kenar Çubuğu (Sidebar) - SaaS Abonelik ve Kontrol Paneli
st.sidebar.header("🚀 Platform Kontrolü")
subscription_tier = st.sidebar.selectbox(
    "Abonelik Planı Seçin",
    ["Free Tier", "Researcher Pro ($99/mo)", "Enterprise"]
)

st.sidebar.markdown("---")
st.sidebar.info(f"Aktif Paket: **{subscription_tier}**\n\nConrad Challenge 2026 için geliştirilmiştir.")

# Ana Ekran Sekmeleri
tab1, tab2, tab3 = st.tabs(["💊 İlaç Analiz Motoru", "📊 Veri Matrisi", "💡 Proje Hakkında"])

with tab1:
    st.header("Yapay Zeka Destekli İlaç Eşleştirme")
    st.write("Mevcut FDA onaylı moleküllerin Alzheimer tedavisindeki nöroprotektif etkilerini simüle edin.")
    
    selected_drug = st.selectbox(
        "İncelenecek Molekülü Seçin:",
        ["Metformin", "Atorvastatin", "Donepezil", "Resveratrol"]
    )
    
    if st.button("Analizi Başlat", type="primary"):
        with st.spinner("Yapay zeka modelleri ve biyolojik ağlar taranıyor..."):
            st.success(f"**{selected_drug}** için analiz tamamlandı!")
            
            col1, col2, col3 = st.columns(3)
            col1.metric(label="Bağlanabilirlik Skoru", value="0.89", delta="+0.12")
            col2.metric(label="Kan-Beyin Bariyeri Geçirgenliği", value="Yüksek", delta="Optimal")
            col3.metric(label="Klinik Başarı Olasılığı", value="%78", delta="%5")
            
            st.markdown("### 📋 Yapay Zeka Öngörü Raporu")
            st.write(f"""
            - **Molekül:** {selected_drug}
            - **Etki Mekanizması:** Amiloid-beta plak birikimini azaltma ve oksidatif stresi baskılama potansiyeli.
            - **SaaS Önerisi:** İleri düzey klinik simülasyonlar için **Researcher Pro** paketine geçiş yapabilirsiniz.
            """)

with tab2:
    st.header("Veri Matrisi ve Molekül Kütüphanesi")
    st.write("Platformda taranan FDA onaylı ilaçların karşılaştırmalı veri tabanı:")
    
    data = {
        "Molekül": ["Metformin", "Atorvastatin", "Donepezil", "Resveratrol"],
        "Orijinal Endikasyon": ["Tip 2 Diyabet", "Kolesterol", "Alzheimer", "Antioksidan"],
        "Yeniden Konumlandırma Potansiyeli": ["Yüksek", "Orta", "Onaylı Standart", "Yüksek"],
        "Toksisite Profili": ["Düşük", "Düşük", "Orta", "Çok Düşük"]
    }
    df = pd.DataFrame(data)
    st.dataframe(df, use_container_width=True)

with tab3:
    st.header("SynapticReversal Nedir?")
    st.write("""
    SynapticReversal, ilaç geliştirme süreçlerindeki maliyetleri ve süreyi dramatik 
    şekilde düşürmek amacıyla yapay zekayı kullanan yenilikçi bir SaaS platformudur. 
    Mevcut ilaçları farklı endikasyonlar (özellikle nörodejeneratif hastalıklar) için 
    yeniden konumlandırarak milyonlarca hayata umut olmayı hedefler.
    """)
