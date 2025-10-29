# Rutinio - Ritmik Odak Asistanı 🌈

## Genel Bakış
Rutinio, **renk ve ritim odaklı** bir odak asistanıdır.
İradeye dayalı zorlamayı azaltıp, kullanıcıyı doğal bir akışa sokar.

### Felsefi Yaklaşım
- **İrade değil, ritim**: Kullanıcı zorlanmaz, akışa girer
- **Renk psikolojisi**: Her aşama farklı bir zihinsel durumu temsil eder
- **Beyin modları**: Alfa, beta, gamma dalgaları arasında yumuşak geçişler
- **Farkındalık**: Sadece "yapmak" değil, "fark etmek" de önemli

### İki Ekran Yapısı
1. **Ana Ekran**: Ayarlar, istatistikler, süre yapılandırmaları
2. **Popup Ekran** (Ana Deneyim): Her zaman üstte kalan, renkli, minimal timer penceresi

## 4 Renkli Aşama 🌈

Her aşama bir renk, bir duygu, bir beyin modu:

### 1. 🟦 Hazırlık (Mavi) - 5 dakika
**"Zihnini ve ortamını hazırla"**
- **Duygu**: Sakinlik, soğukkanlılık, nefes almak
- **Beyin modu**: Alfa dalgaları (stres → odak geçişi)
- **Amaç**: Kaosun yerini düzene bırakması
- **Kullanıcı**: Ortamı hazırlar, müzik seçer, su alır
- **Görsel**: Yumuşak mavi degrade, nefes animasyonu

### 2. 🟩 Odak Bloğu (Yeşil) - 25 dakika
**"Şimdi sadece bir işi yap"**
- **Duygu**: Denge, üretkenlik, huzurlu enerji
- **Beyin modu**: Beta dalgaları (aktif odak)
- **Amaç**: Beyni tek bir göreve yönlendirmek
- **Kullanıcı**: Tek işe odaklanır, akışa girer
- **Görsel**: Minimal yeşil ekran, sadece sayaç + motivasyon cümlesi
- **Örnekler**: "Sadece şu anı yönet", "Bir satır daha, bir adım daha"

### 3. 🟧 Mini Değerlendirme (Turuncu) - 5 dakika
**"Ne yaptığını fark et"**
- **Duygu**: Tatmin, farkındalık, geri bildirim
- **Beyin modu**: Gamma dalgaları (yüksek farkındalık)
- **Amaç**: Küçük "tamamlanmışlık hissi" yaratmak
- **Kullanıcı**: Kısa sorulara cevap verir (opsiyonel)
  - "Ne yaptın?"
  - "En çok zorlandığın şey neydi?"
  - "Bir sonraki adım ne olacak?"
- **Görsel**: Sıcak turuncu tonlar, mini ödül sesi (gong)

### 4. 🟣 Mola (Mor/Pembe) - 10 dakika
**"Zihnini serbest bırak"**
- **Duygu**: Yenilenme, keyif, hafiflik
- **Beyin modu**: Alfa/Theta dalgaları (derin rahatlama)
- **Amaç**: Zihinsel yorgunluğu sıfırlamak
- **Kullanıcı**: Ekrandan uzaklaşır, hareket eder
- **Öneriler**: "Bir bardak su iç", "Pencereyi aç", "Kalk, biraz yürü"
- **Görsel**: Yumuşak mor-pembe degrade, rahatlatıcı müzik

### Döngü Özeti
**Hazırlık (🟦) → Odak (🟩) → Değerlendirme (🟧) → Mola (🟣) → Tekrar**

**Toplam süre**: 45 dakika/döngü
**Tüm süreler ayarlanabilir**

## Teknik Gereksinimler

### GUI Framework
- [x] **GTK4** (Python + PyGObject) - Seçildi ve implementasyonu tamamlandı ✅

**Karar**: GTK4 seçildi - Linux native, modern ve hafif

## Uygulama Mimarisi

### 1. Ana Pencere - Ayarlar & İstatistikler
**Bu pencere, kullanıcının nadiren açacağı bir kontrol panelidir.**

**Özellikler**:
- Temiz, modern arayüz
- Sekme/tab yapısı
- Popup açıkken arka planda kalabilir

**Sekmeler**:

#### 📊 Dashboard Sekmesi
- Bugünkü özet:
  - Tamamlanan döngü sayısı
  - Toplam odak süresi
  - En uzun odak bloğu
- Bu hafta/ay istatistikleri
- Basit grafik (çubuk veya çizgi)

#### ⚙️ Ayarlar Sekmesi
- **Süre Ayarları**:
  - Hazırlık: [5] dakika (slider + input)
  - Odak Bloğu: [25] dakika
  - Mini Değerlendirme: [5] dakika
  - Mola: [10] dakika
  - "Varsayılana Dön" butonu

- **Bildirimler**:
  - ☑ Ses bildirimleri
  - Ses seçimi (dropdown: Gong, Chime, Bell)
  - ☑ Desktop notifications
  - ☑ Tam ekran bildirimi (aşama geçişinde)

- **Davranış**:
  - ☑ Otomatik aşama geçişleri
  - ☑ Uygulamayı başlangıçta çalıştır
  - ☑ Sistem tray'e minimize et

- **Görünüm**:
  - Tema: Light / Dark / Sistem
  - Popup boyutu: Küçük / Orta / Büyük

#### 💬 Motivasyon Cümleleri Sekmesi
- Odak aşamasında gösterilecek cümleler listesi
- Öntanımlı liste + kullanıcı ekleyebilir
- Örnekler:
  - "Sadece şu anı yönet"
  - "Bir satır daha, bir adım daha"
  - "Dikkatini ver, zaman seninle"

#### ℹ️ Hakkında Sekmesi
- Uygulama versiyonu
- Rutinio felsefesi kısa açıklama
- Katkıda bulunanlar / lisans

### 2. Popup Pencere - Ana Deneyim Ekranı ⭐
**Bu pencere, Rutinio'nun kalbidir.**

**Özellikler**:
- Her zaman üstte kalma (`window.set_keep_above(True)`)
- Orta-küçük boyut (~400x300px başlangıç)
- Taşınabilir (draggable)
- Minimal/dekorasyon yok
- **Tam ekran renk geçişleri** (aşamaya göre)
- Yumuşak animasyonlar

**Aşama Bazlı UI**:

#### 🟦 Hazırlık Modu
- Arka plan: Yumuşak mavi degrade animasyonu
- Merkez: "Zihnini hazırla" başlığı
- Sayaç: 05:00 formatında
- Alt kısım: Nefes animasyonu (yavaş in-out)
- Öneriler: "Ortamı düzenle", "Su al", "Telefonu uzaklaştır"

#### 🟩 Odak Modu
- Arka plan: Sade yeşil (tek renk veya minimal degrade)
- Merkez: Büyük sayaç (25:00)
- Motivasyon: Tek satır cümle ("Şu an sadece bir işi yap")
- Minimal kontroller: Sağ altta küçük ikonlar
- **En sade ekran** - dikkat dağıtıcı hiçbir öğe yok

#### 🟧 Değerlendirme Modu
- Arka plan: Sıcak turuncu tonlar
- Başlık: "Bir şeyler tamamlandı 🎯"
- 3 mini soru kartı (isteğe bağlı)
- Sayaç: 05:00
- "Atla" butonu

#### 🟣 Mola Modu
- Arka plan: Mor-pembe degrade (yumuşak)
- Başlık: "Artık rahatla 🌸"
- Öneriler: "Su iç", "Yürü", "Pencereyi aç"
- Sayaç: 10:00
- Rahatlatıcı görsel efektler

**Genel Kontroller** (tüm modlarda):
- Sağ üst: Küçük ayarlar ikonu (ana pencereyi açar)
- Sol üst: Minimize/kapat
- Alt: Küçük play/pause, atla, sıfırla ikonları (hover'da görünür)

## Özellikler

### ✅ MVP (Minimum Viable Product) - TamamLANDI (v0.2.0)
- [x] İki pencere sistemi (popup + ayarlar)
- [x] 4 aşamalı timer engine (Hazırlık → Odak → Değerlendirme → Mola)
- [x] Her aşama için ayarlanabilir süreler
- [x] Aşamaya özel renk geçişleri (mavi/yeşil/turuncu/mor)
- [x] Timer kontrolleri (başlat/duraklat/atla/sıfırla)
- [x] Always-on-top popup pencere (Python-Xlib)
- [x] Aşama geçişlerinde ses bildirimleri (paplay)
- [x] Motivasyon cümleleri (odak aşamasında)
- [x] Ayarların dosyaya kaydedilmesi (JSON)
- [x] Temel istatistikler (günlük tamamlanan döngüler)
- [x] Çerçevesiz, sürüklenebilir popup tasarımı
- [x] Pozisyon hafızası
- [x] Otomatik aşama geçişi

### v0.3 Özellikleri (Planlandı)
- [ ] Desktop notification entegrasyonu (GTK bildirim sistemi)
- [ ] Renk geçişi animasyonları (CSS transitions)
- [ ] Pulse animasyonu (timer bitince)
- [ ] Özelleştirilebilir sesler

### v0.4 Özellikleri (Planlandı)
- [ ] Sistem tray icon + menü
- [ ] Global klavye kısayolları
- [ ] Otomatik başlatma (systemd/autostart)
- [ ] Tema desteği (light/dark mode)

### v1.0 Özellikleri (Hedef - Stabil Release)
- [ ] Haftalık/aylık istatistikler + grafik
- [ ] Özelleştirilebilir motivasyon cümleleri (kullanıcı ekleyebilir)
- [ ] Çoklu monitör desteği
- [ ] Tüm temel özellikler stabil
- [ ] Cross-platform desteği (Windows, macOS)

### v2.0+ (Gelecek) Özellikleri
- [ ] Tam ekran bildirim modu (aşama geçişlerinde)
- [ ] Nefes animasyonları (hazırlık ve mola)
- [ ] Mini değerlendirme notlarını kaydetme
- [ ] Odak bloğu sırasında "dikkat dağıtıcı engelleyici" modu
- [ ] Spotify/müzik entegrasyonu
- [ ] Çoklu profil desteği (iş/ders/hobi)

## Dosya Yapısı
```
rutinio/
├── src/
│   ├── main.py                      # Ana uygulama giriş noktası
│   │
│   ├── windows/
│   │   ├── __init__.py
│   │   ├── popup_window.py          # Always-on-top renkli timer popup
│   │   └── settings_window.py       # Ana ayarlar + istatistik penceresi
│   │
│   ├── timer/
│   │   ├── __init__.py
│   │   ├── timer_engine.py          # Timer mantığı, geri sayım
│   │   ├── phase_manager.py         # Aşama geçişleri, state yönetimi
│   │   └── phases.py                # Phase enum ve tanımlamaları
│   │
│   ├── config/
│   │   ├── __init__.py
│   │   ├── settings.py              # Ayar yönetimi (okuma/yazma)
│   │   └── defaults.py              # Varsayılan değerler
│   │
│   ├── notifications/
│   │   ├── __init__.py
│   │   ├── sound.py                 # Ses bildirimleri (pygame/playsound)
│   │   └── desktop.py               # Linux desktop notifications
│   │
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── colors.py                # Aşama renkleri ve tema tanımları
│   │   └── animations.py            # Renk geçişleri, yumuşak animasyonlar
│   │
│   ├── data/
│   │   ├── __init__.py
│   │   ├── statistics.py            # İstatistik toplama ve kaydetme
│   │   └── motivation.py            # Motivasyon cümleleri yönetimi
│   │
│   └── utils/
│       ├── __init__.py
│       └── helpers.py               # Yardımcı fonksiyonlar
│
├── resources/
│   ├── icons/
│   │   ├── rutinio.png             # Ana ikon
│   │   ├── tray_icon.png           # Sistem tray ikonu
│   │   └── phases/                 # Her aşama için ikonlar (opsiyonel)
│   │
│   ├── sounds/
│   │   ├── chime.ogg               # Aşama geçiş sesi 1
│   │   ├── gong.ogg                # Aşama geçiş sesi 2
│   │   └── bell.ogg                # Aşama geçiş sesi 3
│   │
│   └── fonts/                      # Özel fontlar (opsiyonel)
│
├── data/                           # Kullanıcı verileri (runtime'da oluşur)
│   ├── config.json                 # Kullanıcı ayarları
│   ├── statistics.json             # İstatistikler
│   └── custom_motivation.json      # Özel motivasyon cümleleri
│
├── requirements.txt
├── setup.py                        # Paketleme için
├── README.md
└── LICENSE
```

## Geliştirme Adımları

1. **Framework Seçimi ve Kurulum**
   - Framework kararı
   - Geliştirme ortamı hazırlığı
   - Temel proje yapısı

2. **Timer Engine Geliştirme**
   - 4 aşamalı timer mantığı
   - State management (hazırlık/odak/değerlendirme/mola)
   - Geri sayım sistemi
   - Aşama geçiş mekanizması

3. **Ana Pencere Geliştirme**
   - Temel window oluşturma
   - Süre ayarlama formları
   - Timer kontrol butonları
   - UI layout

4. **Popup Pencere Geliştirme**
   - Always-on-top özelliği
   - Timer display (MM:SS)
   - Mevcut aşama göstergesi
   - Progress bar/circular timer
   - Minimal kontrol butonları
   - Taşınabilirlik

5. **Pencere İletişimi**
   - İki pencere arası veri paylaşımı
   - Timer state senkronizasyonu
   - Signal/slot sistemi

6. **Bildirim Sistemi**
   - Ses bildirimleri
   - Desktop notifications
   - Aşama geçiş uyarıları

7. **Ayar Yönetimi**
   - Config dosyası okuma/yazma
   - Varsayılan süreler
   - Kullanıcı tercihlerini kaydetme

8. **Test ve Paketleme**
   - Farklı Linux dağıtımlarında test
   - .deb/.rpm paket oluşturma

## Sorular ve Kararlar

### Framework Seçimi
**Hangi GUI framework'ü kullanacağız?**
- GTK4: Linux native, modern
- Qt6: Daha zengin widget, cross-platform
- Tauri: Modern, web tabanlı UI

### Varsayılan Değerler

#### Timer Süreleri
- 🟦 Hazırlık: **5 dakika**
- 🟩 Odak Bloğu: **25 dakika**
- 🟧 Mini Değerlendirme: **5 dakika**
- 🟣 Mola: **10 dakika**

**Toplam döngü**: 45 dakika
**Tüm süreler kullanıcı tarafından özelleştirilebilir** (1-60 dakika arası)

#### Renk Paleti
```
Hazırlık:         #5B9BD5 (Sakin Mavi)
Odak:             #70AD47 (Denge Yeşil)
Değerlendirme:    #FFA500 (Farkındalık Turuncu)
Mola:             #B565D8 (Rahatlatıcı Mor)
```

#### Motivasyon Cümleleri (Varsayılan)
Odak aşamasında rastgele gösterilir:
- "Sadece şu anı yönet"
- "Bir satır daha, bir adım daha"
- "Dikkatini ver, zaman seninle"
- "Şu an, tek işin bu"
- "Sessizlik en iyi arkadaşın"

### Programlama Dili
- Python (hızlı geliştirme)
- Rust (performans, güvenlik)
- JavaScript/TypeScript (Electron/Tauri)

### Ek Özellikler
- Sistem tray gerekli mi?
- Global kısayollar olacak mı?
- Tema desteği?

---

## Notlar
Bu plan taslak bir dokümandır. Yukarıdaki kararlar netleştikçe güncellenecektir.
