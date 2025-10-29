#!/usr/bin/env python3
"""
Rutinio - Ritmik Odak Asistanı
Ana uygulama giriş noktası
"""

import gi
gi.require_version('Gtk', '4.0')
from gi.repository import Gtk, Gio, GLib
import sys
import os

# Proje root'unu path'e ekle
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.timer.timer_engine import TimerEngine
from src.config.settings import Settings
from src.windows.popup_window import PopupWindow
from src.windows.settings_window import SettingsWindow


class RutinioApp(Gtk.Application):
    """Rutinio ana uygulama sınıfı"""

    def __init__(self):
        super().__init__(
            application_id="com.rutinio.app",
            flags=Gio.ApplicationFlags.FLAGS_NONE
        )

        self.timer_engine = None
        self.settings = None
        self.popup_window = None
        self.main_window = None  # Gelecekte eklenecek

    def do_activate(self):
        """Uygulama aktive edildiğinde"""

        # Timer engine ve settings (sadece ilk çalışmada)
        if not self.timer_engine:
            self.settings = Settings()
            self.timer_engine = TimerEngine(self.settings)

            # Ayarlardan süreleri yükle
            from src.timer.phases import Phase
            for phase in Phase:
                duration = self.settings.get_phase_duration(phase)
                self.timer_engine.set_phase_duration(phase, duration)

        # Ana ayarlar penceresi oluştur
        if not self.main_window:
            self.main_window = SettingsWindow(self, self.timer_engine, self.settings)
            self.main_window.connect("close-request", self._on_window_close_request)
            self.main_window.present()

        # Popup window oluştur (ama başlangıçta gösterme)
        if not self.popup_window:
            self.popup_window = PopupWindow(self, self.timer_engine, self.settings)
            self.popup_window.connect("close-request", self._on_window_close_request)
            # present() çağırma - kullanıcı açacak

    def do_startup(self):
        """Uygulama başlatıldığında"""
        Gtk.Application.do_startup(self)

        # Menü aksiyonları
        self._setup_actions()

    def _setup_actions(self):
        """Uygulama aksiyonları"""
        # Popup'ı aç/kapat
        toggle_popup_action = Gio.SimpleAction.new("toggle-popup", None)
        toggle_popup_action.connect("activate", self._on_toggle_popup)
        self.add_action(toggle_popup_action)

        # Ayarları aç
        show_settings_action = Gio.SimpleAction.new("show-settings", None)
        show_settings_action.connect("activate", self._on_show_settings)
        self.add_action(show_settings_action)

        # Çıkış
        quit_action = Gio.SimpleAction.new("quit", None)
        quit_action.connect("activate", self._on_quit)
        self.add_action(quit_action)

    def _on_toggle_popup(self, action, param):
        """Popup'ı göster/gizle"""
        if self.popup_window:
            if self.popup_window.is_visible():
                self.popup_window.hide()
            else:
                self.popup_window.show()

    def _on_show_settings(self, action, param):
        """Ayarlar penceresini göster"""
        if self.main_window:
            self.main_window.present()

    def _on_quit(self, action, param):
        """Uygulamadan çık"""
        self.quit()

    def _on_window_close_request(self, window):
        """Pencere kapatma isteği - her iki pencere de kapalıysa uygulamayı kapat"""
        # Kısa bir gecikme ile kontrol et (pencere kapatma işlemi tamamlansın diye)
        GLib.timeout_add(100, self._check_and_quit)
        return False  # Pencere kapanabilir

    def _check_and_quit(self):
        """Her iki pencere de kapalıysa uygulamayı kapat"""
        main_visible = self.main_window and self.main_window.is_visible()
        popup_visible = self.popup_window and self.popup_window.is_visible()

        # Her ikisi de kapalıysa uygulamayı kapat
        if not main_visible and not popup_visible:
            self.quit()

        return False  # Tek seferlik timeout

    def do_shutdown(self):
        """Uygulama kapatılırken"""
        # Ayarları kaydet
        if self.settings:
            self.settings.save()

        Gtk.Application.do_shutdown(self)


def main():
    """Ana fonksiyon"""
    app = RutinioApp()
    return app.run(sys.argv)


if __name__ == "__main__":
    sys.exit(main())
