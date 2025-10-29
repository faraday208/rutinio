# Rutinio - Değişiklik Geçmişi

## [0.2.0] - 2024-10-29

### Popup Window - Tam Yenileme 🚀

#### Yeni Özellikler

**Always-On-Top Sistemi**
- ✅ **Python-Xlib entegrasyonu**: Pencere her zaman üstte kalıyor (YouTube PiP benzeri)
- ✅ **Agresif keep-on-top**: Her 500ms kontrol ile sürekli üstte kalma garantisi
- ✅ **Window manager hints**: `_NET_WM_STATE_ABOVE` ve `_NET_WM_WINDOW_TYPE_UTILITY`

**Modern Tasarım**
- ✅ **Çerçevesiz pencere**: `set_decorated(False)` ile modern, minimal görünüm
- ✅ **Kompakt boyut**: 550×400'den 275×140'a düşürüldü
- ✅ **Sürüklenebilir**: Top bar'dan tutup istediğin yere taşıyabilirsin
- ✅ **Pozisyon hafızası**: Son konumu `~/.config/rutinio/popup_position.json`'da kaydediyor
- ✅ **Default pozisyon**: İlk açılış sağ üst köşede

**Otomasyonlar**
- ✅ **Otomatik aşama geçişi**: Timer bitince otomatik sonraki aşamaya geçer
- ✅ **Ses bildirimi**: `paplay` ile Linux sistem sesi çalar (complete.oga)
- ✅ **Ayar entegrasyonu**: Settings'ten otomatik geçiş ve ses kontrolü

**UI İyileştirmeleri**
- ✅ **Progress bar kaldırıldı**: Daha temiz, minimal tasarım
- ✅ **Yeni CSS**: Şeffaf butonlar, yuvarlatılmış köşeler (sonra kare yapıldı)
- ✅ **Font boyutları**: Tüm elementler yarıya indirildi (kompakt görünüm)
- ✅ **Büyük timer**: 80px'den 40px'e (ama oransal olarak daha belirgin)
- ✅ **Başlık metni**: 12px font boyutu ile okunaklı

#### Düzeltmeler

**Timer Engine**
- ✅ **İlk açılış sorunu**: Ayarlar yüklendikten sonra `remaining_seconds` güncelleniyor
- ✅ **Settings entegrasyonu**: Timer engine artık settings referansını alıyor
- ✅ **Otomatik geçiş kontrolü**: `settings.get_auto_advance()` ile dinamik kontrol

**Drag & Drop**
- ✅ **Python-Xlib ile drag**: GTK4'teki karmaşık event sisteminden kurtulduk
- ✅ **Jitter problemi**: Xlib `configure()` ile sorunsuz sürükleme
- ✅ **Gesture sistem**: GestureDrag ile begin/update events

**Kod Temizliği**
- ✅ **TODO'lar temizlendi**: Kodda hiç TODO kalmadı
- ✅ **Obsolete kod silindi**: Resize handles, eski drag methods kaldırıldı
- ✅ **Random import**: Kullanılmayan import'lar temizlendi
- ✅ **CSS optimize**: Gereksiz transition'lar ve property'ler kaldırıldı

#### Teknik Detaylar

**Yeni Bağımlılıklar**
- Python-Xlib (always-on-top için)
- pulseaudio-utils (paplay komutu)

**Yapılandırma Dosyaları**
- `~/.config/rutinio/popup_position.json` - Popup pozisyon kaydı

**Performans**
- Keep-on-top timer: 500ms interval
- Pozisyon kaydetme timer: 2000ms interval (sadece değişim varsa)

## [0.1.0] - 2024-10-28

### İlk Sürüm (MVP) 🎉

#### Son Dakika Düzeltmeleri & İyileştirmeler
- ✅ **Timer başlangıç gösterimi**: Artık 5:00'dan başlıyor (0:00 hatası düzeltildi)
- ✅ **Reset butonu davranışı**: Reset'e basınca timer durur ve sıfırlanır, otomatik başlamaz
- ✅ **Basitleştirilmiş kontrol**: Ana pencereden timer kontrol butonları kaldırıldı, tüm kontroller popup'ta
- ✅ **Otomatik minimize**: Popup açılınca ana pencere otomatik minimize olur, ekran sadeleşir
- ✅ **Akıllı × butonu**: Popup × butonuna basınca:
  - Ana pencere minimize ise → Popup gizlenir, ana pencere geri gelir
  - Ana pencere kapatılmışsa → Uygulama tamamen kapanır
- ✅ **Kullanıcı dostu başlangıç**: Uygulama açılınca sadece ana pencere görünüyor

#### Eklenen Özellikler

##### Core Functionality
- ✅ 4 aşamalı timer engine (Hazırlık → Odak → Değerlendirme → Mola)
- ✅ Phase yönetimi ve otomatik döngü sistemi
- ✅ Geri sayım timer (1 saniye hassasiyeti)
- ✅ Timer kontrolleri: Başlat, duraklat, atla, sıfırla
- ✅ Aşama süreleri kullanıcı tarafından ayarlanabilir

##### İki Pencere Sistemi

**Ana Pencere (Settings Window)**
- ✅ 📊 Dashboard sekmesi (istatistikler)
- ✅ ⏱️ Timer kontrol sekmesi
- ✅ ⚙️ Ayarlar sekmesi (süre, bildirim ayarları)
- ✅ 💬 Motivasyon cümleleri sekmesi
- ✅ ℹ️ Hakkında sekmesi

**Popup Pencere (Timer Window)**
- ✅ Her zaman üstte kalan küçük pencere
- ✅ Aşamaya özel renkler (🟦 Mavi, 🟩 Yeşil, 🟧 Turuncu, 🟣 Mor)
- ✅ Büyük timer display (MM:SS)
- ✅ Progress bar
- ✅ Motivasyon/öneri mesajları
- ✅ Hızlı kontrol butonları
- ✅ Ana pencereye hızlı erişim (⚙ butonu)

##### Configuration & Data
- ✅ JSON tabanlı ayar sistemi
- ✅ Ayar kaydetme/yükleme
- ✅ Varsayılan değerler
- ✅ Phase bilgileri (renk, süre, mesajlar)

##### UI/UX
- ✅ GTK4 native arayüz
- ✅ CSS ile stilizasyon
- ✅ Aşamaya özel renk geçişleri
- ✅ Responsive tasarım
- ✅ Türkçe arayüz

##### Dokümantasyon
- ✅ README.md - Genel tanıtım
- ✅ plan.md - Detaylı proje planı
- ✅ GETTING_STARTED.md - Kullanıcı kılavuzu
- ✅ DEVELOPMENT.md - Geliştirici notları
- ✅ CHANGELOG.md - Bu dosya

#### Teknik Detaylar
- **Platform**: Linux (Ubuntu/Fedora/Arch)
- **Dil**: Python 3.10+
- **Framework**: GTK4 (PyGObject)
- **Timer**: GLib.timeout
- **Config**: JSON

#### Bilinen Sınırlamalar
- ⚠️ Sistem tray desteği yok
- ⚠️ Sadece Linux desteği
- ⚠️ Wayland desteği sınırlı (X11 gerekli always-on-top için)

---

## Gelecek Sürümler

### [0.3.0] - Planlandı
- [ ] Desktop notifications (GTK bildirim sistemi)
- [ ] Renk geçişi animasyonları (CSS transitions)
- [ ] Pulse animasyonu (timer bitince)
- [ ] Özelleştirilebilir sesler

### [0.4.0] - Planlandı
- [ ] Sistem tray icon
- [ ] Global klavye kısayolları
- [ ] Otomatik başlatma (systemd/autostart)
- [ ] Tema desteği (light/dark mode)

### [1.0.0] - Hedef
- [ ] Tüm temel özellikler stabil
- [ ] Cross-platform desteği (Windows, macOS)
- [ ] Gelişmiş istatistikler
- [ ] İhracat/ithalat ayarlar

---

**İradeyle değil, ritimle. 🌈**
