"""
Rutinio - Ayar Yönetimi
Kullanıcı ayarlarını okuma/yazma
"""

import json
import os
from pathlib import Path
from typing import Any, Optional

from src.config.defaults import (
    DEFAULT_DURATIONS,
    DEFAULT_SOUND_ENABLED,
    DEFAULT_SOUND_FILE,
    DEFAULT_DESKTOP_NOTIFICATIONS,
    DEFAULT_AUTO_ADVANCE,
    DEFAULT_THEME,
    DEFAULT_POPUP_SIZE,
    DEFAULT_START_ON_BOOT,
    DEFAULT_MINIMIZE_TO_TRAY,
    DEFAULT_MOTIVATION_QUOTES,
    CONFIG_FILE
)
from src.timer.phases import Phase


class Settings:
    """Ayar yönetimi sınıfı"""

    def __init__(self, config_file: str = CONFIG_FILE):
        self.config_file = config_file
        self.settings = {}
        self.load()

    def load(self):
        """Ayarları dosyadan yükle"""
        # Dosya yoksa varsayılan ayarları oluştur
        if not os.path.exists(self.config_file):
            self._create_default_settings()
            self.save()
            return

        try:
            with open(self.config_file, 'r', encoding='utf-8') as f:
                self.settings = json.load(f)
        except (json.JSONDecodeError, IOError) as e:
            print(f"Ayarlar yüklenirken hata: {e}")
            self._create_default_settings()

    def save(self):
        """Ayarları dosyaya kaydet"""
        # Klasör yoksa oluştur
        os.makedirs(os.path.dirname(self.config_file), exist_ok=True)

        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.settings, f, indent=2, ensure_ascii=False)
        except IOError as e:
            print(f"Ayarlar kaydedilirken hata: {e}")

    def _create_default_settings(self):
        """Varsayılan ayarları oluştur"""
        self.settings = {
            "durations": {
                "preparation": DEFAULT_DURATIONS[Phase.PREPARATION],
                "focus": DEFAULT_DURATIONS[Phase.FOCUS],
                "review": DEFAULT_DURATIONS[Phase.REVIEW],
                "break": DEFAULT_DURATIONS[Phase.BREAK],
            },
            "notifications": {
                "sound_enabled": DEFAULT_SOUND_ENABLED,
                "sound_file": DEFAULT_SOUND_FILE,
                "desktop_notifications": DEFAULT_DESKTOP_NOTIFICATIONS,
            },
            "behavior": {
                "auto_advance": DEFAULT_AUTO_ADVANCE,
                "start_on_boot": DEFAULT_START_ON_BOOT,
                "minimize_to_tray": DEFAULT_MINIMIZE_TO_TRAY,
            },
            "appearance": {
                "theme": DEFAULT_THEME,
                "popup_size": DEFAULT_POPUP_SIZE,
            },
            "motivation": {
                "quotes": DEFAULT_MOTIVATION_QUOTES.copy(),
            },
            "window_positions": {
                "popup": None,
                "main": None,
            }
        }

    def get(self, key: str, default: Any = None) -> Any:
        """
        Ayar değerini al
        key: "durations.focus" gibi nokta ile ayrılmış path
        """
        keys = key.split('.')
        value = self.settings

        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default

        return value

    def set(self, key: str, value: Any):
        """
        Ayar değerini ayarla
        key: "durations.focus" gibi nokta ile ayrılmış path
        """
        keys = key.split('.')
        settings = self.settings

        # Son key hariç tüm key'lere git
        for k in keys[:-1]:
            if k not in settings:
                settings[k] = {}
            settings = settings[k]

        # Son key'e değeri ata
        settings[keys[-1]] = value

    # Kolaylık metodları
    def get_phase_duration(self, phase: Phase) -> int:
        """Aşama süresini al (dakika)"""
        phase_key = phase.value  # "preparation", "focus", etc.
        return self.get(f"durations.{phase_key}", DEFAULT_DURATIONS[phase])

    def set_phase_duration(self, phase: Phase, minutes: int):
        """Aşama süresini ayarla (dakika)"""
        phase_key = phase.value
        self.set(f"durations.{phase_key}", minutes)

    def get_sound_enabled(self) -> bool:
        """Ses bildirimleri aktif mi?"""
        return self.get("notifications.sound_enabled", DEFAULT_SOUND_ENABLED)

    def set_sound_enabled(self, enabled: bool):
        """Ses bildirimlerini aç/kapat"""
        self.set("notifications.sound_enabled", enabled)

    def get_sound_file(self) -> str:
        """Ses dosyası adı"""
        return self.get("notifications.sound_file", DEFAULT_SOUND_FILE)

    def set_sound_file(self, sound_file: str):
        """Ses dosyasını ayarla"""
        self.set("notifications.sound_file", sound_file)

    def get_auto_advance(self) -> bool:
        """Otomatik aşama geçişi aktif mi?"""
        return self.get("behavior.auto_advance", DEFAULT_AUTO_ADVANCE)

    def set_auto_advance(self, enabled: bool):
        """Otomatik aşama geçişini aç/kapat"""
        self.set("behavior.auto_advance", enabled)

    def get_theme(self) -> str:
        """Tema (light/dark/system)"""
        return self.get("appearance.theme", DEFAULT_THEME)

    def set_theme(self, theme: str):
        """Tema ayarla"""
        self.set("appearance.theme", theme)

    def get_motivation_quotes(self) -> list:
        """Motivasyon cümlelerini al"""
        return self.get("motivation.quotes", DEFAULT_MOTIVATION_QUOTES.copy())

    def add_motivation_quote(self, quote: str):
        """Yeni motivasyon cümlesi ekle"""
        quotes = self.get_motivation_quotes()
        if quote not in quotes:
            quotes.append(quote)
            self.set("motivation.quotes", quotes)

    def remove_motivation_quote(self, quote: str):
        """Motivasyon cümlesini sil"""
        quotes = self.get_motivation_quotes()
        if quote in quotes:
            quotes.remove(quote)
            self.set("motivation.quotes", quotes)

    def reset_to_defaults(self):
        """Tüm ayarları varsayılana döndür"""
        self._create_default_settings()
        self.save()
