# Grup Üyeleri: Ömer Yiğit Aslan, Faruk Bölükbaşıoğlu, Emre Gül
# YBS3123275 Veri Görselleştirme - Bilgi Yarışması (40 Soru)

import streamlit as st
import plotly.express as px
import pandas as pd

# Sayfa ayarları
st.set_page_config(page_title="Coğrafya & Gastronomi Yarışması", page_icon="🌍", layout="centered")

# ---------------------------------------------------------
# 1. SORULAR (Her kategori ve zorluk için 10 soru, toplam 40 soru)
# ---------------------------------------------------------
SORULAR = [
    # ==================== TÜRKİYE COĞRAFYASI - KOLAY (10) ====================
    {
        "soru": "Türkiye'nin yüzölçümü bakımından en büyük ili hangisidir?",
        "secenekler": ["Konya", "Sivas", "Ankara", "Erzurum"],
        "cevap": "Konya",
        "aciklama": "Konya, yaklaşık 40.838 km² yüzölçümü ile Türkiye'nin en geniş ilidir.",
        "kategori": "Türkiye Coğrafyası",
        "zorluk": "Kolay"
    },
    {
        "soru": "Kuru kayısı üretimiyle dünyaca ünlü olan ilimiz hangisidir?",
        "secenekler": ["Malatya", "Aydın", "Giresun", "Rize"],
        "cevap": "Malatya",
        "aciklama": "Malatya, dünya kuru kayısı üretiminin çok büyük bir bölümünü tek başına karşılamaktadır.",
        "kategori": "Türkiye Coğrafyası",
        "zorluk": "Kolay"
    },
    {
        "soru": "Türkiye'nin en yüksek dağı hangisidir?",
        "secenekler": ["Ağrı Dağı", "Erciyes Dağı", "Uludağ", "Süphan Dağı"],
        "cevap": "Ağrı Dağı",
        "aciklama": "Ağrı Dağı, 5.137 metre yüksekliğiyle Türkiye'nin en yüksek noktasıdır.",
        "kategori": "Türkiye Coğrafyası",
        "zorluk": "Kolay"
    },
    {
        "soru": "Türkiye'nin başkenti olan Ankara hangi coğrafi bölgemizde yer alır?",
        "secenekler": ["İç Anadolu Bölgesi", "Marmara Bölgesi", "Karadeniz Bölgesi", "Ege Bölgesi"],
        "cevap": "İç Anadolu Bölgesi",
        "aciklama": "Ankara, İç Anadolu Bölgesi'nin Yukarı Sakarya Bölümü'nde bulunur.",
        "kategori": "Türkiye Coğrafyası",
        "zorluk": "Kolay"
    },
    {
        "soru": "Türkiye'nin en büyük gölü hangisidir?",
        "secenekler": ["Van Gölü", "Tuz Gölü", "Beyşehir Gölü", "Eğirdir Gölü"],
        "cevap": "Van Gölü",
        "aciklama": "Van Gölü, 3.713 km² yüzölçümü ile Türkiye'nin en büyük gölüdür.",
        "kategori": "Türkiye Coğrafyası",
        "zorluk": "Kolay"
    },
    {
        "soru": "Türkiye'de çay üretiminin tamamına yakını hangi bölgede yapılır?",
        "secenekler": ["Karadeniz Bölgesi", "Akdeniz Bölgesi", "Ege Bölgesi", "Marmara Bölgesi"],
        "cevap": "Karadeniz Bölgesi",
        "aciklama": "Özellikle Rize ve çevresindeki bol yağışlı iklim çay tarımı için en uygun ortamı sağlar.",
        "kategori": "Türkiye Coğrafyası",
        "zorluk": "Kolay"
    },
    {
        "soru": "Peri Bacaları ile ünlü Kapadokya bölgesi ağırlıklı olarak hangi ilimizdedir?",
        "secenekler": ["Nevşehir", "Konya", "Kayseri", "Sivas"],
        "cevap": "Nevşehir",
        "aciklama": "Kapadokya'nın merkezi sayılan Göreme ve Ürgüp, Nevşehir sınırları içindedir.",
        "kategori": "Türkiye Coğrafyası",
        "zorluk": "Kolay"
    },
    {
        "soru": "İstanbul Boğazı hangi iki denizi birbirine bağlar?",
        "secenekler": ["Karadeniz ve Marmara", "Ege ve Akdeniz", "Marmara ve Ege", "Karadeniz ve Ege"],
        "cevap": "Karadeniz ve Marmara",
        "aciklama": "İstanbul Boğazı, Karadeniz'i Marmara Denizi'ne bağlayan uluslararası bir su yoludur.",
        "kategori": "Türkiye Coğrafyası",
        "zorluk": "Kolay"
    },
    {
        "soru": "Türkiye'de kaç tane coğrafi bölge bulunmaktadır?",
        "secenekler": ["7", "5", "8", "6"],
        "cevap": "7",
        "aciklama": "Türkiye, 1941 Birinci Coğrafya Kongresi'nde belirlenen 7 coğrafi bölgeye ayrılır.",
        "kategori": "Türkiye Coğrafyası",
        "zorluk": "Kolay"
    },
    {
        "soru": "Pamukkale Travertenleri hangi ilimizde yer alır?",
        "secenekler": ["Denizli", "Aydın", "Muğla", "Antalya"],
        "cevap": "Denizli",
        "aciklama": "UNESCO Dünya Mirası Listesi'ndeki Pamukkale Travertenleri Denizli'dedir.",
        "kategori": "Türkiye Coğrafyası",
        "zorluk": "Kolay"
    },

    # ==================== TÜRKİYE COĞRAFYASI - ZOR (10) ====================
    {
        "soru": "Türkiye'nin en uzun kara sınırına sahip olduğu komşu ülke hangisidir?",
        "secenekler": ["Suriye", "Irak", "İran", "Yunanistan"],
        "cevap": "Suriye",
        "aciklama": "Türkiye'nin Suriye ile olan kara sınırı yaklaşık 911 km ile en uzun kara sınırıdır.",
        "kategori": "Türkiye Coğrafyası",
        "zorluk": "Zor"
    },
    {
        "soru": "Türkiye'de 'Göller Yöresi' olarak bilinen bölge ağırlıklı olarak hangi coğrafi bölgededir?",
        "secenekler": ["Akdeniz Bölgesi", "İç Anadolu Bölgesi", "Ege Bölgesi", "Marmara Bölgesi"],
        "cevap": "Akdeniz Bölgesi",
        "aciklama": "Burdur, Eğirdir ve Beyşehir göllerinin yer aldığı Göller Yöresi, Akdeniz Bölgesi'nin batısında bulunur.",
        "kategori": "Türkiye Coğrafyası",
        "zorluk": "Zor"
    },
    {
        "soru": "Türkiye sınırları içinde doğup yine Türkiye sınırları içinde denize dökülen en uzun akarsu hangisidir?",
        "secenekler": ["Kızılırmak", "Fırat", "Sakarya", "Dicle"],
        "cevap": "Kızılırmak",
        "aciklama": "Kızılırmak, 1.355 km uzunluğuyla tamamı Türkiye içinde akan en uzun nehirdir.",
        "kategori": "Türkiye Coğrafyası",
        "zorluk": "Zor"
    },
    {
        "soru": "Türkiye'nin en doğu ucu olan Dilucu hangi ilimizdedir?",
        "secenekler": ["Iğdır", "Kars", "Ağrı", "Van"],
        "cevap": "Iğdır",
        "aciklama": "Iğdır'ın Aralık ilçesindeki Dilucu, Türkiye'nin en doğu noktasıdır.",
        "kategori": "Türkiye Coğrafyası",
        "zorluk": "Zor"
    },
    {
        "soru": "Aşağıdaki illerden hangisinin hem Karadeniz'e hem de Marmara Denizi'ne kıyısı yoktur?",
        "secenekler": ["Bursa", "İstanbul", "Kocaeli", "Tekirdağ"],
        "cevap": "Bursa",
        "aciklama": "Bursa'nın sadece Marmara Denizi'ne kıyısı varken İstanbul, Kocaeli ve Tekirdağ'ın iki denize kıyısı vardır.",
        "kategori": "Türkiye Coğrafyası",
        "zorluk": "Zor"
    },
    {
        "soru": "Türkiye'nin en büyük tatlı su gölü hangisidir?",
        "secenekler": ["Beyşehir Gölü", "Van Gölü", "Eğirdir Gölü", "İznik Gölü"],
        "cevap": "Beyşehir Gölü",
        "aciklama": "Van Gölü sodalı olduğu için Beyşehir Gölü Türkiye'nin en büyük tatlı su gölüdür.",
        "kategori": "Türkiye Coğrafyası",
        "zorluk": "Zor"
    },
    {
        "soru": "Bafra ve Çarşamba deltaları hangi ilimiz sınırları içinde yer alır?",
        "secenekler": ["Samsun", "Ordu", "Sinop", "Trabzon"],
        "cevap": "Samsun",
        "aciklama": "Kızılırmak'ın oluşturduğu Bafra ve Yeşilırmak'ın oluşturduğu Çarşamba deltaları Samsun'dadır.",
        "kategori": "Türkiye Coğrafyası",
        "zorluk": "Zor"
    },
    {
        "soru": "Türkiye'nin en kuzey ucu olan İnceburun hangi ilimizdedir?",
        "secenekler": ["Sinop", "Kastamonu", "Kırklareli", "Bartın"],
        "cevap": "Sinop",
        "aciklama": "Sinop'taki İnceburun, Türkiye'nin anakara üzerindeki en kuzey noktasıdır.",
        "kategori": "Türkiye Coğrafyası",
        "zorluk": "Zor"
    },
    {
        "soru": "Aşağıdaki illerden hangisi Türkiye'nin en fazla komşu iliyle (8 il) sınırı olan ildir?",
        "secenekler": ["Sivas", "Ankara", "Konya", "Erzurum"],
        "cevap": "Sivas",
        "aciklama": "Sivas; Kayseri, Yozgat, Tokat, Ordu, Giresun, Erzincan, Malatya ve Kahramanmaraş ile komşudur.",
        "kategori": "Türkiye Coğrafyası",
        "zorluk": "Zor"
    },
    {
        "soru": "Türkiye'de yıllık yağış miktarının en az olduğu ilimiz hangisidir?",
        "secenekler": ["Iğdır", "Konya", "Şanlıurfa", "Karaman"],
        "cevap": "Iğdır",
        "aciklama": "Çevresi yüksek dağlarla çevrili bir çöküntü ovasında yer alan Iğdır, mikroklima özelliğiyle en az yağış alan ildir.",
        "kategori": "Türkiye Coğrafyası",
        "zorluk": "Zor"
    },

    # ==================== DÜNYA MUTFAĞI - KOLAY (10) ====================
    {
        "soru": "Ünlü 'Suşi' (Sushi) yemeği hangi ülkenin geleneksel mutfağına aittir?",
        "secenekler": ["Japonya", "Çin", "Güney Kore", "Tayland"],
        "cevap": "Japonya",
        "aciklama": "Suşi, sirkeli pirinç ve genellikle çiğ deniz ürünleriyle hazırlanan klasik bir Japon yemeğidir.",
        "kategori": "Dünya Mutfağı",
        "zorluk": "Kolay"
    },
    {
        "soru": "İtalyan mutfağının dünyaca ünlü tatlısı 'Tiramisu'nun ana aromalarından biri hangisidir?",
        "secenekler": ["Kahve", "Çilek", "Limon", "Tarçın"],
        "cevap": "Kahve",
        "aciklama": "Tiramisu, espresso kahve ile ıslatılmış kedi dili bisküvileri ve mascarpone peyniriyle yapılır.",
        "kategori": "Dünya Mutfağı",
        "zorluk": "Kolay"
    },
    {
        "soru": "Meksika mutfağının vazgeçilmezi olan 'Guacamole' sosunun ana malzemesi nedir?",
        "secenekler": ["Avokado", "Patlıcan", "Kabak", "Biber"],
        "cevap": "Avokado",
        "aciklama": "Guacamole, olgun avokadonun limon suyu, tuz ve çeşitli baharatlarla ezilmesiyle hazırlanır.",
        "kategori": "Dünya Mutfağı",
        "zorluk": "Kolay"
    },
    {
        "soru": "Fransız mutfağına ait, ince hamurlu ve hem tatlı hem tuzlu yapılabilen yiyecek hangisidir?",
        "secenekler": ["Krep", "Waffle", "Kruvasan", "Taco"],
        "cevap": "Krep",
        "aciklama": "Krep (Crêpe), Fransa'nın Brittany bölgesinden dünyaya yayılan ince bir hamur işidir.",
        "kategori": "Dünya Mutfağı",
        "zorluk": "Kolay"
    },
    {
        "soru": "Klasik Margherita pizzanın üzerine eklenen yeşil bitki hangisidir?",
        "secenekler": ["Fesleğen", "Maydanoz", "Dereotu", "Ispanak"],
        "cevap": "Fesleğen",
        "aciklama": "Margherita pizza, İtalyan bayrağını temsilen domates, mozzarella ve taze fesleğenle hazırlanır.",
        "kategori": "Dünya Mutfağı",
        "zorluk": "Kolay"
    },
    {
        "soru": "Orta Doğu mutfağının ünlü mezesi 'Humus'un ana malzemesi nedir?",
        "secenekler": ["Nohut", "Mercimek", "Fasulye", "Bezelye"],
        "cevap": "Nohut",
        "aciklama": "Humus, haşlanmış nohutun tahin, limon suyu, sarımsak ve zeytinyağı ile ezilmesiyle yapılır.",
        "kategori": "Dünya Mutfağı",
        "zorluk": "Kolay"
    },
    {
        "soru": "Yemeklerde kullanılan 'Köri' baharat karışımı en çok hangi ülke mutfağıyla özdeşleşmiştir?",
        "secenekler": ["Hindistan", "İtalya", "Almanya", "Brezilya"],
        "cevap": "Hindistan",
        "aciklama": "Zerdeçal, kişniş ve kimyon gibi baharatlardan oluşan köri, Hint mutfağının temel lezzetlerindendir.",
        "kategori": "Dünya Mutfağı",
        "zorluk": "Kolay"
    },
    {
        "soru": "Kahvaltılarda sıkça tüketilen hilal şeklindeki 'Kruvasan' hangi ülkeyle özdeşleşmiştir?",
        "secenekler": ["Fransa", "İspanya", "İngiltere", "İtalya"],
        "cevap": "Fransa",
        "aciklama": "Kat kat tereyağlı hamuruyla kruvasan, Fransız fırın kültürünün simgelerinden biridir.",
        "kategori": "Dünya Mutfağı",
        "zorluk": "Kolay"
    },
    {
        "soru": "İtalya'nın Napoli kentinden dünyaya yayılan meşhur yuvarlak hamur yemeği hangisidir?",
        "secenekler": ["Pizza", "Lazanya", "Risotto", "Taco"],
        "cevap": "Pizza",
        "aciklama": "Modern pizza, 19. yüzyılda İtalya'nın Napoli kentinde şekillenmiştir.",
        "kategori": "Dünya Mutfağı",
        "zorluk": "Kolay"
    },
    {
        "soru": "Meksika mutfağında mısır veya buğday unundan yapılan küçük lavaşların içine et ve sebze konularak yenilen yemeğe ne denir?",
        "secenekler": ["Taco", "Ramen", "Falafel", "Paella"],
        "cevap": "Taco",
        "aciklama": "Taco, katlanmış tortilla ekmeğinin içine çeşitli malzemeler doldurularak servis edilir.",
        "kategori": "Dünya Mutfağı",
        "zorluk": "Kolay"
    },

    # ==================== DÜNYA MUTFAĞI - ZOR (10) ====================
    {
        "soru": "Geleneksel 'Paella' yemeği hangi Avrupa ülkesinin simgesidir?",
        "secenekler": ["İspanya", "Portekiz", "Fransa", "Yunanistan"],
        "cevap": "İspanya",
        "aciklama": "Safranlı pirinç, deniz ürünleri veya et ile geniş bir tavada pişirilen Paella, İspanya'nın Valensiya bölgesine özgüdür.",
        "kategori": "Dünya Mutfağı",
        "zorluk": "Zor"
    },
    {
        "soru": "Japon mutfağına ait fermente soya fasulyesinden yapılan ve çorbalarda kullanılan ezmenin adı nedir?",
        "secenekler": ["Miso", "Wasabi", "Tofu", "Sake"],
        "cevap": "Miso",
        "aciklama": "Miso, Japonya'da özellikle kahvaltılarda içilen geleneksel miso çorbasının ana bileşenidir.",
        "kategori": "Dünya Mutfağı",
        "zorluk": "Zor"
    },
    {
        "soru": "Kore mutfağının dünyaca ünlü fermente lahana turşusuna ne ad verilir?",
        "secenekler": ["Kimchi", "Bibimbap", "Ramen", "Gyoza"],
        "cevap": "Kimchi",
        "aciklama": "Kimchi, Çin lahanası, kırmızı biber ve sarımsakla fermente edilerek yapılan temel Kore yemeğidir.",
        "kategori": "Dünya Mutfağı",
        "zorluk": "Zor"
    },
    {
        "soru": "Yumurtalı, makarnalı ve kremasız orijinal İtalyan 'Carbonara' sosunda hangi peynir kullanılır?",
        "secenekler": ["Pecorino Romano", "Cheddar", "Gouda", "Mozzarella"],
        "cevap": "Pecorino Romano",
        "aciklama": "Geleneksel Roma usulü Carbonara, koyun sütünden yapılan Pecorino Romano peyniriyle hazırlanır.",
        "kategori": "Dünya Mutfağı",
        "zorluk": "Zor"
    },
    {
        "soru": "İngiliz mutfağında pazar günleri fırında etin yanında servis edilen kabarık hamur işinin adı nedir?",
        "secenekler": ["Yorkshire Pudding", "Scone", "Croissant", "Brioche"],
        "cevap": "Yorkshire Pudding",
        "aciklama": "Yorkshire Pudding, un, yumurta ve sütle yapılan tuzlu bir İngiliz garnitürüdür.",
        "kategori": "Dünya Mutfağı",
        "zorluk": "Zor"
    },
    {
        "soru": "Fransız mutfağının sebzeli güveç yemeği 'Ratatouille' hangi bölgeden çıkmıştır?",
        "secenekler": ["Provence", "Normandiya", "Bretanya", "Alsas"],
        "cevap": "Provence",
        "aciklama": "Patlıcan, kabak, biber ve domatesle yapılan Ratatouille, Güney Fransa'nın Provence bölgesine aittir.",
        "kategori": "Dünya Mutfağı",
        "zorluk": "Zor"
    },
    {
        "soru": "Vietnam mutfağının dünyaca ünlü pirinç eriştesi ve et suyuyla yapılan çorbasının adı nedir?",
        "secenekler": ["Pho", "Pad Thai", "Laksa", "Tom Yum"],
        "cevap": "Pho",
        "aciklama": "Pho, aromatik baharatlarla uzun süre kaynatılmış et suyuna pirinç eriştesi eklenerek yapılır.",
        "kategori": "Dünya Mutfağı",
        "zorluk": "Zor"
    },
    {
        "soru": "İtalyan tatlısı 'Panna Cotta'nın kelime anlamı nedir?",
        "secenekler": ["Pişmiş krema", "Soğuk süt", "Tatlı peynir", "Yumuşak hamur"],
        "cevap": "Pişmiş krema",
        "aciklama": "Panna Cotta, şekerli kremanın jelatinle kıvamlandırılıp soğutulmasıyla hazırlanan bir Kuzey İtalya tatlısıdır.",
        "kategori": "Dünya Mutfağı",
        "zorluk": "Zor"
    },
    {
        "soru": "Fas mutfağının konik kapaklı toprak tencerede pişirilen geleneksel yemeğine ne denir?",
        "secenekler": ["Tajin", "Kuskus", "Harira", "Falafel"],
        "cevap": "Tajin",
        "aciklama": "Tajin, adını pişirildiği özel konik kapaklı toprak tencereden alan yavaş pişmiş bir Kuzey Afrika yemeğidir.",
        "kategori": "Dünya Mutfağı",
        "zorluk": "Zor"
    },
    {
        "soru": "Tayland mutfağının fıstıklı, limonlu ve pirinç eriştesiyle yapılan meşhur sokak yemeği hangisidir?",
        "secenekler": ["Pad Thai", "Udon", "Dim Sum", "Bao"],
        "cevap": "Pad Thai",
        "aciklama": "Pad Thai, wok tavada hızlıca sote edilen pirinç eriştesi, yumurta, soya filizi ve yer fıstığıyla hazırlanır.",
        "kategori": "Dünya Mutfağı",
        "zorluk": "Zor"
    }
]

# ---------------------------------------------------------
# 2. BAŞLIK VE YAN MENÜ (Ekstra Özellikler)
# ---------------------------------------------------------
st.title("🌍 Coğrafya & Dünya Mutfağı Yarışması")
st.write("Aşağıdaki soruları yanıtla, lezzet ve coğrafya bilgini grafiklerle test et!")

with st.sidebar:
    st.header("🎮 Yarışma Ayarları")
    oyuncu_adi = st.text_input("Adınız nedir?", placeholder="Örn: Ömer")
    
    secilen_kategori = st.selectbox(
        "Kategori Seçin",
        ["Tümü", "Türkiye Coğrafyası", "Dünya Mutfağı"]
    )
    
    secilen_zorluk = st.radio(
        "Zorluk Modu",
        ["Tümü", "Kolay", "Zor"]
    )

# Filtreleme işlemi
aktif_sorular = [
    s for s in SORULAR
    if (secilen_kategori == "Tümü" or s["kategori"] == secilen_kategori)
    and (secilen_zorluk == "Tümü" or s["zorluk"] == secilen_zorluk)
]

st.info(f"Seçili filtreye göre **{len(aktif_sorular)} soru** gösteriliyor.")

if not aktif_sorular:
    st.warning("Seçtiğiniz filtrelere uygun soru bulunamadı. Lütfen yan menüden 'Tümü' seçeneğini deneyin.")
    st.stop()

# ---------------------------------------------------------
# 3. SORU EKRANI
# ---------------------------------------------------------
st.divider()
kullanici_cevaplari = {}

for i, s in enumerate(aktif_sorular):
    st.subheader(f"{i+1}. {s['soru']}")
    st.caption(f"Kategori: {s['kategori']} | Zorluk: {s['zorluk']}")
    kullanici_cevaplari[i] = st.radio(
        f"Soru {i+1} seçenekleri:",
        s["secenekler"],
        index=None,
        key=f"soru_{i}",
        label_visibility="collapsed"
    )
    st.write("")

# ---------------------------------------------------------
# 4. SONUÇ HESAPLAMA VE GRAFİKLER
# ---------------------------------------------------------
if st.button("✅ Yarışmayı Bitir ve Sonuçları Gör", type="primary"):
    dogru_sayisi = 0
    yanlis_sayisi = 0
    bos_sayisi = 0
    kategori_istatistik = {}

    st.divider()
    st.header("📊 Sonuç Ekranı")

    for i, s in enumerate(aktif_sorular):
        kat = s["kategori"]
        if kat not in kategori_istatistik:
            kategori_istatistik[kat] = {"Doğru": 0, "Toplam": 0}
        kategori_istatistik[kat]["Toplam"] += 1

        verilen = kullanici_cevaplari[i]
        if verilen is None:
            bos_sayisi += 1
            st.warning(f"**Soru {i+1}:** Boş bıraktınız. (Doğru: {s['cevap']}) — *{s['aciklama']}*")
        elif verilen == s["cevap"]:
            dogru_sayisi += 1
            kategori_istatistik[kat]["Doğru"] += 1
            st.success(f"**Soru {i+1}:** Doğru! — *{s['aciklama']}*")
        else:
            yanlis_sayisi += 1
            st.error(f"**Soru {i+1}:** Yanlış! Cevabınız: {verilen} | Doğru: {s['cevap']} — *{s['aciklama']}*")

    toplam_soru = len(aktif_sorular)
    puan = int((dogru_sayisi / toplam_soru) * 100)
    hitap = oyuncu_adi if oyuncu_adi.strip() != "" else "Gezgin"

    st.subheader(f"Tebrikler {hitap}! Puanın: {puan} / 100")
    if puan == 100:
        st.balloons()
        st.success(f"Tam puan {hitap}! Hem haritaya hem de mutfağa çok hakimsin! 🏆")
    elif puan >= 70:
        st.info(f"Harika sonuç {hitap}! İyi bir kültür birikimin var. 👏")
    elif puan >= 40:
        st.warning(f"Fena değil {hitap}, biraz daha seyahat ve tadım gerek! 👍")
    else:
        st.error(f"Sorun değil {hitap}, açıklamaları okuyup tekrar deneyebilirsin! 💪")

    # Yan yana 2 geliştirilmiş grafik
    col1, col2 = st.columns(2)

    with col1:
        df_genel = pd.DataFrame({
            "Durum": ["Doğru", "Yanlış", "Boş"],
            "Sayı": [dogru_sayisi, yanlis_sayisi, bos_sayisi]
        })
        fig1 = px.pie(
            df_genel,
            values="Sayı",
            names="Durum",
            title="Genel Başarı Dağılımı",
            color="Durum",
            color_discrete_map={"Doğru": "#27ae60", "Yanlış": "#c0392b", "Boş": "#7f8c8d"},
            hole=0.45
        )
        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        df_kat = pd.DataFrame([
            {"Kategori": k, "Doğru Sayısı": v["Doğru"]}
            for k, v in kategori_istatistik.items()
        ])
        fig2 = px.bar(
            df_kat,
            x="Kategori",
            y="Doğru Sayısı",
            title="Kategoriye Göre Doğru Sayısı",
            color="Kategori",
            color_discrete_sequence=["#e67e22", "#2980b9"]
        )
        fig2.update_yaxes(dtick=1)
        st.plotly_chart(fig2, use_container_width=True)