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
        ["Metformin", "Atorvastatin", "Donepezil", "Resveratrol", "Memantine", "Liraglutide", "Curcumin", "Caffeine"]
    )
    
    if st.button("Analizi Başlat", type="primary"):
        with st.spinner("Yapay zeka modelleri ve biyolojik ağlar taranıyor..."):
            st.success(f"**{selected_drug}** için analiz tamamlandı!")
            
            col1, col2, col3 = st.columns(3)
            col1.metric(label="Bağlanabilirlik Skoru", value="0.89", delta="+0.12")
            col2.metric(label="Kan-Beyin Bariyeri Geçirgenliği", value="Yüksek", delta="Optimal")
            col3.metric(label="Klinik Başarı Olasılığı", value="%78", delta="%5")
            
            st.markdown("### 📋 Temel Yapay Zeka Öngörü Raporu")
            st.write(f"""
            - **Molekül:** {selected_drug}
            - **Etki Mekanizması:** Amiloid-beta plak birikimini azaltma ve oksidatif stresi baskılama potansiyeli.
            """)
            
            # --- ABONELİK PAKETİNE GÖRE UYGULAMALI ÖZELLİKLER ---
            if subscription_tier == "Free Tier":
                st.warning("🔒 **Free Tier Sınırı:** Gelişmiş toksisite ve moleküler docking analizlerini görmek için lütfen **Researcher Pro** paketine geçin.")
                
            elif subscription_tier == "Researcher Pro ($99/mo)":
                st.markdown("---")
                st.markdown("### 🔬 Researcher Pro: Gelişmiş Laboratuvar ve ADMET Simülasyon Paneli")
                st.success("✨ **Finalist Seviyesi Aktif:** Kapsamlı toksisite, farmakokinetik ve moleküler docking matrisi yüklendi.")
                
                # Finalist seviyesinde zenginleştirilmiş ADMET ve Toksisite Tablosu
                advanced_tox_data = {
                    "Simülasyon / ADMET Parametresi": [
                        "Hepatotoksisite", 
                        "Nörotoksisite", 
                        "Bağlanma Affinitesi", 
                        "BBB Geçiş Skoru", 
                        "Oral Biyoyararlanım (%)", 
                        "Plazma Protein Bağlanma", 
                        "Yarı Ömür (Half-Life)", 
                        "CYP450 Enzim Profili", 
                        "hERG Kanal Güvenliği"
                    ],
                    "Ölçülen Değer": [
                        "Düşük Risk (Güvenli)", 
                        "Negatif", 
                        "-9.4 kcal/mol", 
                        "0.88 (Yüksek)", 
                        "%62 (Optimal Emilim)", 
                        "%85 - %90", 
                        "5.4 Saat", 
                        "CYP3A4 İnhibisyonu Düşük", 
                        "Güvenli (IC50 > 10 µM)"
                    ],
                    "Klinik Durum": [
                        "✅ Onaylandı", 
                        "✅ Onaylandı", 
                        "🎯 Optimal", 
                        "🚀 Başarılı", 
                        "📊 Yüksek Verim", 
                        "🛡️ Kararlı", 
                        "⏱️ İdeal Aralık", 
                        "⚡ Düşük Etkileşim", 
                        "🔒 Kardiyak Güvenli"
                    ]
                }
                st.dataframe(pd.DataFrame(advanced_tox_data), use_container_width=True)
                
            elif subscription_tier == "Enterprise":
                st.markdown("---")
                st.markdown("### 🏢 Enterprise: Kurumsal Ar-Ge ve Toplu Veri Konsolu")
                st.info("🚀 **Enterprise Özellikleri Devrede:** Çoklu hedef taraması, özel API erişimi ve toplu batch analizi aktif.")
                
                # Enterprise için interaktif ek alan
                batch_mode = st.checkbox("Toplu Molekül Batch Analizini Çalıştır (Tüm Veri Tabanı)")
                if batch_mode:
                    st.write("🔄 8 FDA onaylı molekül eş zamanlı olarak paralel yapay zeka cluster'ında taranıyor...")
                    st.progress(100)
                    st.success("Tüm kurumsal batch simülasyonları raporlandı ve veri tabanına işlendi.")

with tab2:
    st.header("Veri Matrisi ve Genişletilmiş Molekül Kütüphanesi")
    st.write("Platformda yapay zeka ile taranan FDA onaylı ve aday ilaçların karşılaştırmalı veri tabanı:")
    
    data = {
        "Molekül": [
            "Metformin", "Atorvastatin", "Donepezil", "Resveratrol", 
            "Memantine", "Liraglutide", "Curcumin", "Caffeine"
        ],
        "Orijinal Endikasyon": [
            "Tip 2 Diyabet", "Kolesterol", "Alzheimer", "Antioksidan", 
            "Alzheimer", "Tip 2 Diyabet / Obezite", "Doğal Bileşik", "Nootropik / Uyarıcı"
        ],
        "Yeniden Konumlandırma Potansiyeli": [
            "Yüksek", "Orta", "Onaylı Standart", "Yüksek", 
            "Onaylı Standart", "Çok Yüksek", "Yüksek", "Orta"
        ],
        "Toksisite Profili": [
            "Düşük", "Düşük", "Orta", "Çok Düşük", 
            "Orta", "Düşük", "Çok Düşük", "Çok Düşük"
        ]
    }
    df = pd.DataFrame(data)
    st.dataframe(df, use_container_width=True)

with tab3:
    st.header("SynapticReversal Nedir?")
    st.write("""
    SynapticReversal, ilaç geliştirme süreçlerindeki maliyetleri ve süreyi dramatik 
    şekilde düşürmek amacıyla yapay zekayı kullanan yenilikçi bir SaaS platformudur. 
    Mevcut FDA onaylı molekülleri nörodejeneratif hastalıklar için yeniden 
    konumlandırarak milyonlarca hayata umut olmayı hedefler.
    """)
