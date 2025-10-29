"""
Rutinio - Settings Window
Ana ayarlar ve istatistik penceresi
"""

import gi
gi.require_version('Gtk', '4.0')
from gi.repository import Gtk, Gdk
import random

from src.timer.timer_engine import TimerEngine
from src.timer.phases import Phase, PhaseInfo
from src.config.settings import Settings
from src.config.defaults import APP_NAME, APP_VERSION, APP_TAGLINE


class SettingsWindow(Gtk.ApplicationWindow):
    """Ana ayarlar ve kontrol penceresi"""

    def __init__(self, app, timer_engine: TimerEngine, settings: Settings):
        super().__init__(application=app, title=f"{APP_NAME} - Ayarlar")

        self.timer_engine = timer_engine
        self.settings = settings

        # Pencere ayarları
        self.set_default_size(700, 500)
        self.set_resizable(True)

        # Header bar
        header = Gtk.HeaderBar()
        self.set_titlebar(header)

        # Ana container
        main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        self.set_child(main_box)

        # Notebook (sekmeler)
        self.notebook = Gtk.Notebook()
        self.notebook.set_vexpand(True)
        main_box.append(self.notebook)

        # Sekmeleri oluştur
        self._build_dashboard_tab()
        self._build_timer_tab()
        self._build_settings_tab()
        self._build_motivation_tab()
        self._build_about_tab()

        # CSS
        self._apply_css()

    def _build_dashboard_tab(self):
        """📊 Dashboard sekmesi - İstatistikler"""
        scroll = Gtk.ScrolledWindow()
        scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)

        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=20)
        box.set_margin_start(30)
        box.set_margin_end(30)
        box.set_margin_top(30)
        box.set_margin_bottom(30)
        scroll.set_child(box)

        # Başlık
        title = Gtk.Label(label="📊 İstatistikler")
        title.set_css_classes(["title-1"])
        title.set_halign(Gtk.Align.START)
        box.append(title)

        # Bugünkü özet
        today_frame = self._create_frame("Bugün")
        today_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        today_frame.set_child(today_box)

        state = self.timer_engine.get_state_info()

        cycles_label = Gtk.Label(
            label=f"🔄 Tamamlanan Döngüler: {state['cycles_completed']}"
        )
        cycles_label.set_halign(Gtk.Align.START)
        today_box.append(cycles_label)

        focus_label = Gtk.Label(
            label=f"⏱️ Toplam Odak Süresi: {state['total_focus_time']} dakika"
        )
        focus_label.set_halign(Gtk.Align.START)
        today_box.append(focus_label)

        box.append(today_frame)

        # Mevcut durum
        status_frame = self._create_frame("Mevcut Durum")
        status_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        status_frame.set_child(status_box)

        phase_label = Gtk.Label(
            label=f"{PhaseInfo.get_info(state['phase']).get('emoji')} Aşama: {state['phase_name']}"
        )
        phase_label.set_halign(Gtk.Align.START)
        status_box.append(phase_label)

        time_label = Gtk.Label(
            label=f"⏰ Kalan Süre: {state['remaining_formatted']}"
        )
        time_label.set_halign(Gtk.Align.START)
        status_box.append(time_label)

        running_label = Gtk.Label(
            label=f"▶️ Durum: {'Çalışıyor' if state['is_running'] else 'Durdu'}"
        )
        running_label.set_halign(Gtk.Align.START)
        status_box.append(running_label)

        box.append(status_frame)

        self.notebook.append_page(scroll, Gtk.Label(label="Dashboard"))

    def _build_timer_tab(self):
        """⏱️ Timer kontrol sekmesi"""
        scroll = Gtk.ScrolledWindow()
        scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)

        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=20)
        box.set_margin_start(30)
        box.set_margin_end(30)
        box.set_margin_top(30)
        box.set_margin_bottom(30)
        scroll.set_child(box)

        # Başlık
        title = Gtk.Label(label="⏱️ Timer Penceresi")
        title.set_css_classes(["title-1"])
        title.set_halign(Gtk.Align.START)
        box.append(title)

        # Açıklama
        desc = Gtk.Label(label="Timer kontrollerini popup pencereden yapabilirsiniz.")
        desc.set_halign(Gtk.Align.START)
        desc.set_css_classes(["dim-label"])
        desc.set_margin_bottom(20)
        box.append(desc)

        # Timer Popup'ı aç/kapat
        popup_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=15)
        popup_box.set_halign(Gtk.Align.CENTER)
        popup_box.set_margin_top(10)
        popup_box.set_margin_bottom(20)

        show_popup_btn = Gtk.Button(label="🪟 Timer Popup'ı Aç")
        show_popup_btn.set_size_request(180, 50)
        show_popup_btn.connect("clicked", self._on_show_popup_clicked)
        popup_box.append(show_popup_btn)

        hide_popup_btn = Gtk.Button(label="❌ Timer Popup'ı Gizle")
        hide_popup_btn.set_size_request(180, 50)
        hide_popup_btn.connect("clicked", self._on_hide_popup_clicked)
        popup_box.append(hide_popup_btn)

        box.append(popup_box)

        # Aşama seçimi
        phase_frame = self._create_frame("Aşama Seç")
        phase_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        phase_frame.set_child(phase_box)

        for phase in Phase:
            info = PhaseInfo.get_info(phase)
            btn = Gtk.Button(
                label=f"{info.get('emoji')} {info.get('name_tr')} ({info.get('duration_default')} dk)"
            )
            btn.connect("clicked", self._on_phase_select, phase)
            phase_box.append(btn)

        box.append(phase_frame)

        self.notebook.append_page(scroll, Gtk.Label(label="Timer"))

    def _build_settings_tab(self):
        """⚙️ Ayarlar sekmesi"""
        scroll = Gtk.ScrolledWindow()
        scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)

        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=20)
        box.set_margin_start(30)
        box.set_margin_end(30)
        box.set_margin_top(30)
        box.set_margin_bottom(30)
        scroll.set_child(box)

        # Başlık
        title = Gtk.Label(label="⚙️ Ayarlar")
        title.set_css_classes(["title-1"])
        title.set_halign(Gtk.Align.START)
        box.append(title)

        # Süre ayarları
        duration_frame = self._create_frame("Aşama Süreleri (dakika)")
        duration_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=15)
        duration_frame.set_child(duration_box)

        self.duration_spinners = {}

        for phase in Phase:
            info = PhaseInfo.get_info(phase)
            row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)

            label = Gtk.Label(label=f"{info.get('emoji')} {info.get('name_tr')}:")
            label.set_xalign(0)
            label.set_hexpand(True)
            row.append(label)

            spinner = Gtk.SpinButton()
            spinner.set_range(1, 60)
            spinner.set_increments(1, 5)
            spinner.set_value(self.settings.get_phase_duration(phase))
            spinner.connect("value-changed", self._on_duration_changed, phase)
            self.duration_spinners[phase] = spinner
            row.append(spinner)

            duration_box.append(row)

        box.append(duration_frame)

        # Bildirim ayarları
        notif_frame = self._create_frame("Bildirimler")
        notif_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        notif_frame.set_child(notif_box)

        sound_switch = Gtk.Switch()
        sound_switch.set_active(self.settings.get_sound_enabled())
        sound_switch.connect("state-set", self._on_sound_switch)
        sound_row = self._create_setting_row("🔊 Ses Bildirimleri", sound_switch)
        notif_box.append(sound_row)

        auto_switch = Gtk.Switch()
        auto_switch.set_active(self.settings.get_auto_advance())
        auto_switch.connect("state-set", self._on_auto_advance_switch)
        auto_row = self._create_setting_row("⏭️ Otomatik Aşama Geçişi", auto_switch)
        notif_box.append(auto_row)

        box.append(notif_frame)

        # Kaydet butonu
        save_btn = Gtk.Button(label="💾 Ayarları Kaydet")
        save_btn.set_halign(Gtk.Align.CENTER)
        save_btn.set_size_request(200, 40)
        save_btn.connect("clicked", self._on_save_settings)
        box.append(save_btn)

        self.notebook.append_page(scroll, Gtk.Label(label="Ayarlar"))

    def _build_motivation_tab(self):
        """💬 Motivasyon cümleleri sekmesi"""
        scroll = Gtk.ScrolledWindow()
        scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)

        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=20)
        box.set_margin_start(30)
        box.set_margin_end(30)
        box.set_margin_top(30)
        box.set_margin_bottom(30)
        scroll.set_child(box)

        # Başlık
        title = Gtk.Label(label="💬 Motivasyon Cümleleri")
        title.set_css_classes(["title-1"])
        title.set_halign(Gtk.Align.START)
        box.append(title)

        subtitle = Gtk.Label(label="Odak aşamasında gösterilecek motivasyon cümleleri")
        subtitle.set_halign(Gtk.Align.START)
        subtitle.set_css_classes(["dim-label"])
        box.append(subtitle)

        # Liste
        quotes = self.settings.get_motivation_quotes()
        for quote in quotes:
            quote_label = Gtk.Label(label=f"• {quote}")
            quote_label.set_halign(Gtk.Align.START)
            quote_label.set_wrap(True)
            box.append(quote_label)

        self.notebook.append_page(scroll, Gtk.Label(label="Motivasyon"))

    def _build_about_tab(self):
        """ℹ️ Hakkında sekmesi"""
        scroll = Gtk.ScrolledWindow()
        scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)

        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=20)
        box.set_margin_start(30)
        box.set_margin_end(30)
        box.set_margin_top(30)
        box.set_margin_bottom(30)
        box.set_valign(Gtk.Align.CENTER)
        scroll.set_child(box)

        # Logo/İsim
        name_label = Gtk.Label(label=f"🌈 {APP_NAME}")
        name_label.set_css_classes(["title-1"])
        box.append(name_label)

        # Tagline
        tagline_label = Gtk.Label(label=APP_TAGLINE)
        tagline_label.set_css_classes(["title-3"])
        box.append(tagline_label)

        # Versiyon
        version_label = Gtk.Label(label=f"Versiyon {APP_VERSION}")
        version_label.set_css_classes(["dim-label"])
        box.append(version_label)

        # Açıklama
        desc = Gtk.Label()
        desc.set_markup(
            "<b>Rutinio</b>, renk ve ritim odaklı bir odak asistanıdır.\n\n"
            "İradeye dayalı zorlamayı azaltıp, kullanıcıyı doğal bir akışa sokar.\n\n"
            "<b>4 Aşama:</b>\n"
            "🟦 Hazırlık - Zihnini sakinleştir\n"
            "🟩 Odak - Tek işe yoğunlaş\n"
            "🟧 Değerlendirme - Farkında ol\n"
            "🟣 Mola - Dinlen ve yenile\n"
        )
        desc.set_justify(Gtk.Justification.CENTER)
        desc.set_wrap(True)
        box.append(desc)

        # Motto
        motto = Gtk.Label(label="İradeyle değil, ritimle. 🌈")
        motto.set_css_classes(["title-2"])
        motto.set_margin_top(20)
        box.append(motto)

        self.notebook.append_page(scroll, Gtk.Label(label="Hakkında"))

    def _create_frame(self, title: str) -> Gtk.Frame:
        """Çerçeve oluştur"""
        frame = Gtk.Frame()
        frame.set_label(title)
        frame.set_margin_top(10)
        return frame

    def _create_setting_row(self, label_text: str, widget: Gtk.Widget) -> Gtk.Box:
        """Ayar satırı oluştur"""
        row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)

        label = Gtk.Label(label=label_text)
        label.set_xalign(0)
        label.set_hexpand(True)
        row.append(label)

        row.append(widget)

        return row

    def _apply_css(self):
        """CSS stilleri uygula"""
        css = """
        .title-1 {
            font-size: 24px;
            font-weight: bold;
        }
        .title-2 {
            font-size: 18px;
            font-weight: bold;
        }
        .title-3 {
            font-size: 14px;
        }
        .dim-label {
            opacity: 0.7;
        }
        """
        css_provider = Gtk.CssProvider()
        css_provider.load_from_data(css.encode())
        Gtk.StyleContext.add_provider_for_display(
            Gdk.Display.get_default(),
            css_provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

    # Event Handlers
    def _on_phase_select(self, button, phase: Phase):
        """Aşama seç"""
        self.timer_engine.set_phase(phase)

    def _on_show_popup_clicked(self, button):
        """Timer popup'ı göster"""
        app = self.get_application()
        if app and hasattr(app, 'popup_window') and app.popup_window:
            app.popup_window.present()
            # Ana pencereyi minimize et
            self.minimize()

    def _on_hide_popup_clicked(self, button):
        """Timer popup'ı gizle"""
        app = self.get_application()
        if app and hasattr(app, 'popup_window') and app.popup_window:
            app.popup_window.hide()

    def _on_duration_changed(self, spinner, phase: Phase):
        """Süre değişti"""
        value = int(spinner.get_value())
        self.timer_engine.set_phase_duration(phase, value)

    def _on_sound_switch(self, switch, state):
        """Ses bildirimi switch"""
        self.settings.set_sound_enabled(state)

    def _on_auto_advance_switch(self, switch, state):
        """Otomatik geçiş switch"""
        self.settings.set_auto_advance(state)

    def _on_save_settings(self, button):
        """Ayarları kaydet"""
        # Süreleri kaydet
        for phase, spinner in self.duration_spinners.items():
            duration = int(spinner.get_value())
            self.settings.set_phase_duration(phase, duration)
            self.timer_engine.set_phase_duration(phase, duration)

        self.settings.save()

        # Timer'ı sıfırla - yeni süreler geçerli olsun
        self.timer_engine.reset()

        # Başarı mesajı
        dialog = Gtk.AlertDialog()
        dialog.set_message("Ayarlar kaydedildi! ✅")
        dialog.set_detail("Değişiklikler uygulandı. Timer sıfırlandı.")
        dialog.show(self)
