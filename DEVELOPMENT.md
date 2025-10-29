# Rutinio - Geliştirme Notları

## Proje Durumu

### ✅ Tamamlanan (MVP)

#### Core Functionality
- [x] 4 aşamalı timer engine (Hazırlık → Odak → Değerlendirme → Mola)
- [x] Phase yönetimi ve döngü sistemi
- [x] Geri sayım timer (saniye hassasiyeti)
- [x] Timer kontrolleri (başlat/duraklat/atla/sıfırla)

#### UI/UX
- [x] Popup pencere (GTK4)
- [x] Aşamaya özel renkler (mavi/yeşil/turuncu/mor)
- [x] CSS stilizasyon
- [x] Timer display (MM:SS formatı)
- [x] Motivasyon/öneri mesajları
- [x] Always-on-top (Python-Xlib)
- [x] Çerçevesiz tasarım
- [x] Sürüklenebilir pencere (drag & drop)
- [x] Pozisyon hafızası
- [x] Otomatik aşama geçişi
- [x] Ses bildirimleri (paplay)

#### Configuration
- [x] Settings sistemi (JSON tabanlı)
- [x] Phase süreleri ayarlanabilir
- [x] Varsayılan değerler
- [x] Ayar kaydetme/yükleme

#### Code Organization
- [x] Modüler mimari
- [x] Phases module (renk, süre tanımlamaları)
- [x] Timer engine (mantık ayrımı)
- [x] Settings management
- [x] Colors/styling module

### 🚧 Geliştirme Aşamasında

#### v0.3 - Bildirimler ve Animasyonlar
- [ ] Desktop notifications (GTK bildirim sistemi)
- [ ] Renk geçişi animasyonları (CSS transitions)
- [ ] Pulse animasyonu (timer bitince)
- [ ] Özelleştirilebilir sesler

#### v0.4 - Sistem Entegrasyonu
- [ ] Sistem tray icon
- [ ] Global klavye kısayolları
- [ ] Otomatik başlatma (systemd/autostart)
- [ ] Tema desteği (light/dark mode)

### 📋 Sonraki Sürümler (v1.0+)

#### v1.0 - Tam Özellikli
- [ ] Sistem tray icon
- [ ] Otomatik başlatma
- [ ] Global klavye kısayolları
- [ ] Çoklu monitör desteği
- [ ] Pencere pozisyon kaydetme

#### v2.0 - Gelişmiş Özellikler
- [ ] Tam ekran bildirim modu
- [ ] Nefes animasyonları
- [ ] Mini değerlendirme notları
- [ ] Dikkat dağıtıcı engelleyici mod
- [ ] Profil sistemi (iş/ders/hobi)

## Teknik Detaylar

### Teknoloji Stack
- **Dil**: Python 3.10+
- **GUI Framework**: GTK4 (PyGObject)
- **Timer**: GLib.timeout (GTK main loop)
- **Window Management**: Python-Xlib (always-on-top)
- **Audio**: PulseAudio (paplay)
- **Config**: JSON

### Mimari

```
src/
├── main.py                 # Uygulama giriş noktası (GTK Application)
├── timer/
│   ├── timer_engine.py     # Timer mantığı, geri sayım
│   └── phases.py           # Phase enum, bilgileri, renkler
├── windows/
│   ├── popup_window.py     # Ana timer popup
│   └── settings_window.py  # (TODO) Ayarlar penceresi
├── config/
│   ├── defaults.py         # Varsayılan değerler
│   └── settings.py         # Settings CRUD
└── ui/
    └── colors.py           # Renk yönetimi, animasyonlar
```

### Design Patterns
- **Observer Pattern**: Timer callbacks (on_tick, on_phase_complete)
- **Singleton-ish**: Settings, TimerEngine (app level)
- **Model-View separation**: TimerEngine (model) vs PopupWindow (view)

### State Management
- Timer durumu: TimerEngine içinde
- UI durumu: Her pencere kendi state'ini yönetir
- Global config: Settings singleton

## Geliştirme Kılavuzu

### Yeni Özellik Ekleme

1. **Plan.md'yi güncelle**: Özelliği dokümante et
2. **Modül oluştur**: İlgili klasöre yeni modül ekle
3. **Test et**: Manuel test (şimdilik)
4. **Entegre et**: main.py veya ilgili pencereye entegre et

### Renk/Tema Değişikliği
- `src/timer/phases.py`: PhaseInfo.PHASES dict'ini düzenle
- `src/ui/colors.py`: Tema renklerini düzenle

### Yeni Aşama Ekleme
1. `Phase` enum'a ekle
2. `PhaseInfo.PHASES` dict'e bilgilerini ekle
3. `get_next_phase()` fonksiyonunu güncelle

### CSS Stilleri
- Her pencere kendi CSS'ini yönetir
- `Gtk.CssProvider` kullanılır
- Dinamik CSS (aşama rengine göre)

## Bilinen Sorunlar

### GTK4 Specific
- [x] ~~`set_keep_above()` GTK4'te farklı çalışıyor~~ → Python-Xlib ile çözüldü (v0.2.0)
- [x] ~~Pencere taşıma (drag) tam implementasyonu yok~~ → GestureDrag ile çözüldü (v0.2.0)
- [ ] Wayland desteği sınırlı (X11 gerekli always-on-top için)

### Performance
- GLib.timeout 1000ms - yeterince hassas
- CSS animasyonları optimize edilebilir

### Platform
- Şu an sadece Linux
- Windows/Mac desteği yok (şimdilik)

## Katkıda Bulunma

### Code Style
- PEP 8 uyumlu
- Docstring'ler: Google style
- Type hints kullan (mümkün olduğunca)

### Commit Messages
```
feat: yeni özellik ekle
fix: hata düzelt
docs: dokümantasyon güncelle
style: stil değişiklikleri
refactor: kod yeniden yapılandır
```

### Test Etme
```bash
# Manuel test
python3 src/main.py

# Hata ayıklama
python3 -m pdb src/main.py
```

## Kaynaklar

### GTK4 Dökümantasyonu
- https://docs.gtk.org/gtk4/
- https://pygobject.readthedocs.io/

### Python GI
- https://gnome.pages.gitlab.gnome.org/pygobject/

### Renk Psikolojisi
- Mavi: Sakinlik, güven
- Yeşil: Denge, büyüme
- Turuncu: Enerji, yaratıcılık
- Mor: Maneviyat, rahatlama

---

**Happy Coding! 🌈**
