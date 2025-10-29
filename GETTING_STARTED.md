# Rutinio - Başlangıç Kılavuzu 🌈

## Hoş Geldiniz!

Rutinio'yu seçtiğiniz için teşekkürler! Bu kılavuz, uygulamayı ilk kez kullanmaya başlamanıza yardımcı olacak.

## Hızlı Başlangıç

### 1. Kurulum

```bash
# Gerekli sistem paketlerini kur (Ubuntu/Debian)
sudo apt install python3-gi python3-gi-cairo gir1.2-gtk-4.0 libgirepository1.0-dev python3-xlib pulseaudio-utils

# veya Fedora
sudo dnf install python3-gobject gtk4 python3-cairo-devel gobject-introspection-devel python3-xlib pulseaudio-utils

# veya Arch Linux
sudo pacman -S python-gobject gtk4 python-xlib pulseaudio

# Python bağımlılıklarını kur
pip install -r requirements.txt
```

### 2. İlk Çalıştırma

```bash
# Basit yol
./rutinio.sh

# Veya direkt Python ile
python3 src/main.py
```

## Rutinio Nasıl Çalışır?

### 🌈 4 Renkli Aşama

Rutinio, her biri farklı bir zihinsel durumu temsil eden 4 aşamadan oluşur:

#### 1. 🟦 Hazırlık (5 dakika)
- **Amaç**: Zihnini ve ortamını hazırlamak
- **Ne yapmalı**: Ortamı düzenle, su al, telefonu uzaklaştır
- **Hissetmen gereken**: Sakinlik, soğukkanlılık

#### 2. 🟩 Odak Bloğu (25 dakika)
- **Amaç**: Tek bir işe odaklanmak
- **Ne yapmalı**: Sadece bir işi yap, akışa gir
- **Hissetmen gereken**: Denge, üretkenlik

#### 3. 🟧 Mini Değerlendirme (5 dakika)
- **Amaç**: Ne yaptığını fark etmek
- **Ne yapmalı**: Kısa bir özet çıkar, not al
- **Hissetmen gereken**: Tatmin, farkındalık

#### 4. 🟣 Mola (10 dakika)
- **Amaç**: Zihnini dinlendirmek
- **Ne yapmalı**: Ekrandan uzaklaş, hareket et, su iç
- **Hissetmen gereken**: Yenilenme, keyif

**Toplam döngü**: 45 dakika

### 🪟 İki Pencere Sistemi

Rutinio iki pencere ile çalışır:

#### 1. Ana Pencere (Başlangıçta Açılır)
Uygulama açıldığında ilk gördüğün pencere. Buradan:
- **📊 Dashboard**: İstatistikleri gör
- **⏱️ Timer Kontrol**: Timer'ı başlat/duraklat, aşama seç
- **🪟 Timer Popup'ı Aç**: Küçük timer penceresini aç
- **⚙️ Ayarlar**: Süreleri ayarla, bildirimleri yapılandır
- **💬 Motivasyon**: Motivasyon cümlelerini gör

#### 2. Popup Pencere (İstediğinde Aç)
Küçük, her zaman üstte kalan timer penceresi:
- **▶/⏸**: Timer'ı başlat/duraklat
- **⏭**: Sonraki aşamaya atla
- **⟲**: Mevcut aşamayı sıfırla
- **⚙**: Ana pencereyi aç
- **–**: Minimize et
- **×**: Popup'ı gizle (uygulamayı kapatmaz)

### 🎮 Kullanım Akışı

1. **Uygulama başlatıldığında** → Ana pencere açılır
2. **"🪟 Timer Popup'ı Aç"** butonuna bas → Küçük timer penceresi belirir
3. **Popup'ta ▶ butonuna bas** → Timer başlar
4. **Çalışmaya odaklan** → Popup her zaman üstte kalır
5. **Timer bittikçe** → Renkler değişir (mavi→yeşil→turuncu→mor)
6. **Ayar yapmak istersen** → Popup'taki ⚙ butonuna bas veya ana pencereye dön

## İpuçları

### İlk Kez Kullanıyorsan

1. **İlk döngüyü bitir**: Tam bir döngüyü (45 dakika) tamamla
2. **Süreleri ayarlama**: İlk döngüden sonra süreler sana uygun gelmiyorsa ayarla
3. **Aşamaları ciddiye al**: Her aşamanın bir amacı var, es geçme

### Verimlilik İçin

1. **Hazırlık aşamasını atla**: Ortamın hazırsa, hazırlığı atlayabilirsin (⏭)
2. **Mola aşamasında ekranı bırak**: Gerçekten dinlenmen için ekrandan uzaklaş
3. **Odak sırasında bildirimler kapalı**: Telefon ve bildirimleri kapat

### Özelleştirme

Ayarlar sekmesinden:
- ✅ Aşama sürelerini değiştirebilirsin (1-60 dakika)
- ✅ Ses bildirimlerini açıp kapayabilirsin
- ✅ Otomatik aşama geçişini ayarlayabilirsin
- ✅ Motivasyon cümlelerini görebilirsin

Yakında eklenecek:
- 🔜 Ses dosyaları (chime, gong, bell)
- 🔜 Desktop bildirimler
- 🔜 Özel motivasyon cümleleri ekleme

## Sorun Giderme

### Uygulama açılmıyor
```bash
# GTK4 kurulu mu kontrol et
python3 -c "import gi; gi.require_version('Gtk', '4.0'); from gi.repository import Gtk; print('OK')"
```

### Pencere üstte kalmıyor
v0.2.0'da Python-Xlib kullanılarak tamamen düzeltildi. Popup pencere artık YouTube PiP gibi her zaman üstte kalıyor.

## Sonraki Adımlar

- [ ] İlk döngünü tamamla
- [ ] Kendi ritimini bul
- [ ] Süreleri ihtiyacına göre ayarla (yakında)
- [ ] Geri bildirim ver: github.com/rutinio/rutinio

---

**İradeyle değil, ritimle. 🌈**

Rutinio, seni zorlamaz - sadece bir ritim sunar.
Sen de bu ritme uyum sağla, akışa gir.
