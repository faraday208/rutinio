"""
Rutinio - Varsayılan Değerler
Uygulama genelinde kullanılan varsayılan ayarlar
"""

from src.timer.phases import Phase

# Uygulama bilgileri
APP_NAME = "Rutinio"
APP_VERSION = "0.1.0"
APP_TAGLINE = "Ritmik Odak Asistanı"

# Timer varsayılan süreleri (dakika)
DEFAULT_DURATIONS = {
    Phase.PREPARATION: 5,
    Phase.FOCUS: 25,
    Phase.REVIEW: 5,
    Phase.BREAK: 10
}

# Popup pencere ayarları
POPUP_WINDOW_WIDTH = 400
POPUP_WINDOW_HEIGHT = 300
POPUP_WINDOW_OPACITY = 0.95

# Ana pencere ayarları
MAIN_WINDOW_WIDTH = 700
MAIN_WINDOW_HEIGHT = 500

# Bildirim ayarları
DEFAULT_SOUND_ENABLED = True
DEFAULT_SOUND_FILE = "chime"  # chime, gong, bell
DEFAULT_DESKTOP_NOTIFICATIONS = True
DEFAULT_AUTO_ADVANCE = True  # Otomatik aşama geçişi

# Görünüm ayarları
DEFAULT_THEME = "system"  # light, dark, system
DEFAULT_POPUP_SIZE = "medium"  # small, medium, large

# Davranış ayarları
DEFAULT_START_ON_BOOT = False
DEFAULT_MINIMIZE_TO_TRAY = True

# İstatistik ayarları
ENABLE_STATISTICS = True

# Motivasyon cümleleri (Focus aşamasında gösterilir)
DEFAULT_MOTIVATION_QUOTES = [
    "Sadece şu anı yönet",
    "Bir satır daha, bir adım daha",
    "Dikkatini ver, zaman seninle",
    "Şu an, tek işin bu",
    "Sessizlik en iyi arkadaşın",
    "Her adım bir başarı",
    "Odaklan, akışa gir",
    "Zaman senin yanında"
]

# Dosya yolları
CONFIG_FILE = "data/config.json"
STATISTICS_FILE = "data/statistics.json"
CUSTOM_MOTIVATION_FILE = "data/custom_motivation.json"

# Ses dosyaları
SOUND_FILES = {
    "chime": "resources/sounds/chime.ogg",
    "gong": "resources/sounds/gong.ogg",
    "bell": "resources/sounds/bell.ogg"
}

# Pencere pozisyon kaydetme
SAVE_WINDOW_POSITION = True
