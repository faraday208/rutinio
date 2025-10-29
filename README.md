# Rutinio 🌈

**Ritmik Odak Asistanı**

Rutinio, renk ve ritim odaklı bir odak asistanıdır. İradeye dayalı zorlamayı azaltıp, kullanıcıyı doğal bir akışa sokar.

## Felsefi Yaklaşım

- **İrade değil, ritim**: Kullanıcı zorlanmaz, akışa girer
- **Renk psikolojisi**: Her aşama farklı bir zihinsel durumu temsil eder
- **Beyin modları**: Alfa, beta, gamma dalgaları arasında yumuşak geçişler
- **Farkındalık**: Sadece "yapmak" değil, "fark etmek" de önemli

## 4 Renkli Aşama

1. 🟦 **Hazırlık (Mavi)** - 5 dakika: "Zihnini ve ortamını hazırla"
2. 🟩 **Odak Bloğu (Yeşil)** - 25 dakika: "Şimdi sadece bir işi yap"
3. 🟧 **Mini Değerlendirme (Turuncu)** - 5 dakika: "Ne yaptığını fark et"
4. 🟣 **Mola (Mor/Pembe)** - 10 dakika: "Zihnini serbest bırak"

**Toplam döngü**: 45 dakika

## Kurulum

### Gereksinimler

- Python 3.10+
- GTK4
- PyGObject
- Python-Xlib (always-on-top için)
- PulseAudio (ses bildirimleri için)

### Linux (Ubuntu/Debian)

```bash
# Sistem bağımlılıkları
sudo apt install python3-gi python3-gi-cairo gir1.2-gtk-4.0 libgirepository1.0-dev python3-xlib pulseaudio-utils

# Python bağımlılıkları
pip install -r requirements.txt
```

### Fedora

```bash
sudo dnf install python3-gobject gtk4 python3-cairo-devel gobject-introspection-devel
pip install -r requirements.txt
```

### Arch Linux

```bash
sudo pacman -S python-gobject gtk4
pip install -r requirements.txt
```

## Kullanım

```bash
# Basit yol
./rutinio.sh

# Veya direkt Python ile
python3 src/main.py
```

## Özellikler

### İki Pencere Sistemi

#### 1. 🏠 Ana Pencere (Başlangıçta Açılır)
Kontrol merkezi - buradan her şeyi yönet:
- 📊 **Dashboard**: İstatistikler, tamamlanan döngüler, odak süresi
- ⏱️ **Timer Penceresi**: Popup'ı aç/gizle, aşama seçimi
- ⚙️ **Ayarlar**: Süre ayarları, bildirim ayarları
- 💬 **Motivasyon**: Özelleştirilebilir motivasyon cümleleri
- ℹ️ **Hakkında**: Uygulama bilgileri ve felsefe

#### 2. 🪟 Popup Pencere (İsteğe Bağlı)
Kompakt, modern timer penceresi (275×140px):
- ✅ **Always-on-top**: Her zaman üstte kalır (YouTube PiP gibi)
- ✅ **Çerçevesiz tasarım**: Modern, minimal görünüm
- ✅ **Sürüklenebilir**: Top bar'dan tutup istediğin yere taşı
- ✅ **Pozisyon hafızası**: Son konumu hatırlar, oradan açılır
- ✅ **Renkli aşama gösterimi**: 🟦 Hazırlık → 🟩 Odak → 🟧 Değerlendirme → 🟣 Mola
- ✅ **Büyük timer sayacı**: 40px monospace font ile net görünüm
- ✅ **Otomatik geçiş**: Aşama bitince otomatik sonrakine geçer
- ✅ **Ses bildirimi**: Aşama tamamlandığında ses çalar
- ✅ **Hızlı kontroller**: Başlat, Geç, Yenile butonları
- ✅ **Aşama mesajları**: Her aşama için özel başlık metni
- ✅ **Ayar butonu**: Ana pencereye hızlı erişim
- ✅ **Akıllı kapatma**: Ana pencereyi geri getirir veya uygulamayı kapatır

### 🎯 Kullanım Akışı
1. Uygulama başlar → **Ana pencere** açılır
2. "Timer Penceresi" → "🪟 Timer Popup'ı Aç" → **Popup** belirir, ana pencere minimize olur
3. Popup'ta **▶** → Timer başlar → Çalışmaya odaklan
4. Sadece popup kalır → Minimal dikkat dağınıklığı!

## Geliştirme

- Detaylı plan ve mimari için: [plan.md](plan.md)
- Geliştirici notları için: [DEVELOPMENT.md](DEVELOPMENT.md)
- Kullanım kılavuzu için: [GETTING_STARTED.md](GETTING_STARTED.md)

## Lisans

MIT License - Detaylar için LICENSE dosyasına bakın.

## Katkıda Bulunma

Pull request'ler açığız! Büyük değişiklikler için önce bir issue açarak tartışalım.

---

## 🙏 Credits

**Rutinio** is developed by:
- **Design & Concept**: [@faraday208](https://github.com/faraday208) (Ahmet Faruk Alaçam)
- **Development**: Built with [Claude Code](https://claude.ai) (Anthropic AI)
- **License**: [MIT](LICENSE)

_Pair programming with AI - where human creativity meets computational power._ 🤝

---

**İradeyle değil, ritimle. 🌈**
