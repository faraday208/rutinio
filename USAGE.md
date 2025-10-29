# Rutinio - Kullanım Kılavuzu 🌈

## 🚀 Hızlı Başlangıç

### 1. Uygulamayı Başlat
```bash
./rutinio.sh
# veya
python3 src/main.py
```

### 2. Ana Pencere Açılır
Uygulama başladığında **sadece ana pencere** açılır. Bu senin kontrol merkezin.

### 3. Timer Popup'ı Aç
1. Ana pencerede **"Timer Penceresi"** sekmesine git
2. **"🪟 Timer Popup'ı Aç"** butonuna bas
3. Küçük popup penceresi açılır ve **ana pencere otomatik minimize olur**

### 4. Timer'ı Başlat
Popup pencerede **▶** butonuna bas ve timer başlar!

## 🪟 İki Pencere Sistemi

### Ana Pencere (Kontrol Merkezi)

#### 📊 Dashboard Sekmesi
- Bugünkü istatistikler
- Tamamlanan döngü sayısı
- Toplam odak süresi
- Mevcut durum (hangi aşama, ne kadar kaldı)

#### ⏱️ Timer Penceresi Sekmesi
- **🪟 Timer Popup'ı Aç**: Timer popup penceresini aç (ana pencere otomatik minimize olur)
- **❌ Timer Popup'ı Gizle**: Timer popup penceresini gizle
- **Aşama Seç**: İstediğin aşamaya direkt geç (4 aşama butonları)

**Not**: Timer kontrollerini (başlat/duraklat/sıfırla) popup pencereden yaparsın.

#### ⚙️ Ayarlar Sekmesi
**Aşama Süreleri**
- 🟦 Hazırlık: 1-60 dakika (varsayılan 5)
- 🟩 Odak Bloğu: 1-60 dakika (varsayılan 25)
- 🟧 Mini Değerlendirme: 1-60 dakika (varsayılan 5)
- 🟣 Mola: 1-60 dakika (varsayılan 10)

**Bildirimler**
- 🔊 Ses Bildirimleri: Açık/Kapalı
- ⏭️ Otomatik Aşama Geçişi: Açık/Kapalı

**💾 Ayarları Kaydet** butonuna basmayı unutma!

#### 💬 Motivasyon Sekmesi
Odak aşamasında gösterilen motivasyon cümleleri

#### ℹ️ Hakkında Sekmesi
Rutinio hakkında bilgi

### Popup Pencere (Timer)

Küçük, minimal, her zaman üstte kalan pencere.

**Üst Bar:**
- 🟦🟩🟧🟣 Emoji: Mevcut aşama
- Aşama Adı: "Hazırlık", "Odak Bloğu", vb.
- **⚙**: Ana pencereyi aç
- **–**: Minimize et
- **×**: Popup'ı gizle (uygulamayı kapatmaz)

**Merkez:**
- Aşama başlığı (örn: "Şimdi sadece bir işi yap")
- **25:00** formatında büyük timer
- Motivasyon/öneri mesajı

**Alt Kontroller:**
- **▶/⏸**: Başlat/Duraklat
- **⏭**: Sonraki aşamaya atla
- **⟲**: Sıfırla (timer durur ve başlangıç süresine döner, tekrar start'a basmalısın)

**Üst Kontroller (Sağ):**
- **⚙**: Ana pencereyi aç
- **–**: Popup'ı minimize et
- **×**: Akıllı kapat
  - Ana pencere minimize ise → Popup'ı gizle + Ana pencereyi geri getir
  - Ana pencere kapatılmışsa → Uygulamayı tamamen kapat

## 🌈 4 Aşamalı Döngü

### 🟦 Hazırlık (5 dakika)
**"Zihnini ve ortamını hazırla"**

Popup'ta gösterilecek öneriler:
- "Ortamı düzenle"
- "Müziğini seç"
- "Su al"
- "Telefonu uzaklaştır"

**Ne yapmalı:** Çalışma ortamını hazırla, dikkat dağıtıcıları kaldır

### 🟩 Odak Bloğu (25 dakika)
**"Şimdi sadece bir işi yap"**

Popup'ta gösterilecek motivasyon:
- "Sadece şu anı yönet"
- "Bir satır daha, bir adım daha"
- "Dikkatini ver, zaman seninle"

**Ne yapmalı:** Tek bir işe odaklan, dikkat dağıtmadan çalış

### 🟧 Mini Değerlendirme (5 dakika)
**"Ne yaptığını fark et"**

Popup'ta gösterilecek sorular:
- "Ne yaptın?"
- "En çok zorlandığın şey neydi?"
- "Bir sonraki adım ne olacak?"

**Ne yapmalı:** Kısa bir özet çıkar, notlarını al

### 🟣 Mola (10 dakika)
**"Zihnini serbest bırak"**

Popup'ta gösterilecek öneriler:
- "Bir bardak su iç"
- "Pencereyi aç"
- "Kalk, biraz yürü"

**Ne yapmalı:** Ekrandan uzaklaş, hareket et, dinlen

**Döngü tamamlandı!** 🎉 Tekrar başlayabilirsin.

## 💡 İpuçları

### Verimlilik
1. **Otomatik minimize** - Popup açılınca ana pencere minimize olur, ekran sadeleşir
2. **Popup her zaman üstte** - Çalışırken timer'ı her zaman görebilirsin
3. **Tüm kontroller popup'ta** - Ana pencereyi kapatabilirsin, popup yeterli
4. **Aşamaları atlayabilirsin** - Hazırlık gereksizse ⏭ ile atla
5. **Süreleri özelleştir** - İlk döngüden sonra sana uygun süreleri ayarla

### Öneriler
1. **İlk döngüyü tam bitir** - Sistemi anlamak için
2. **Mola aşamasını atma** - Dinlenmek çok önemli
3. **Odak sırasında bildirimleri kapat** - Telefon ve masaüstü bildirimleri
4. **Popup'ı taşıma** - Üst bardan sürükleyerek istediğin yere koy

### Klavye Kısayolları
Henüz yok - v0.2'de eklenecek!

## 🔧 Sorun Giderme

### Popup × butonuna bastım ama uygulama kapanmadı
- Ana pencere minimize durumundaysa × butonu ana pencereyi geri getirir
- Uygulamayı tamamen kapatmak istiyorsan:
  1. Ana pencereyi manuel kapat (×)
  2. Sonra popup'ta × bas → Uygulama kapanır

### Popup üstte kalmıyor
- v0.2.0'da Python-Xlib ile tamamen düzeltildi
- Her zaman üstte kalma garantisi (500ms interval kontrolü ile)

### Timer geri sayım başlamıyor
- Popup'taki ▶ butonuna bastığından emin ol
- Ana pencerede timer durumunu kontrol et (Dashboard sekmesi)

### Ayarlar kaydedilmiyor
- Ayarlar sekmesinde "💾 Ayarları Kaydet" butonuna bas

## 🎯 Örnek Bir Döngü

1. **Uygulama aç** → Ana pencere belirir
2. **"Timer Penceresi" sekmesine git**
3. **"🪟 Timer Popup'ı Aç"** → Popup açılır, ana pencere minimize olur, mavi ekran (Hazırlık, 5:00)
4. **Popup'ta ▶ butonuna bas** → Timer başlar
5. **5 dakika hazırlık** → Ortamını düzenle
6. **Otomatik yeşil ekrana geçer** → 25 dakika Odak
7. **Çalış, akışa gir** → Popup her zaman üstte
8. **Otomatik turuncu ekrana geçer** → 5 dakika Değerlendirme
9. **Not al, değerlendir**
10. **Otomatik mor ekrana geçer** → 10 dakika Mola
11. **Kalk, yürü, dinlen**
12. **Döngü bitti!** → İstersen popup'taki ▶ ile tekrar başlat

**Toplam:** 45 dakika
**Kontrol:** Tamamı popup pencereden yapılır

---

**İradeyle değil, ritimle. 🌈**

Rutinio seni zorlamaz - sadece bir ritim sunar.
Sen de bu ritme uyum sağla, akışa gir.
