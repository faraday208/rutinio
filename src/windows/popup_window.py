"""
Rutinio - Popup Window
Her zaman üstte kalan, renkli, minimal timer penceresi
"""

import gi
gi.require_version('Gtk', '4.0')
from gi.repository import Gtk, Gdk, GLib

from src.timer.timer_engine import TimerEngine
from src.timer.phases import Phase, PhaseInfo
from src.ui.colors import PhaseColors
from src.config.settings import Settings


class PopupWindow(Gtk.ApplicationWindow):
    """Always-on-top popup timer window"""

    def __init__(self, app, timer_engine: TimerEngine, settings: Settings):
        super().__init__(application=app, title="Rutinio Timer")

        self.timer_engine = timer_engine
        self.settings = settings

        # Pencere ayarları - En kompakt tasarım
        self.set_default_size(275, 140)
        self.set_resizable(True)

        # Sağ üst köşeye konumlandır
        self.connect('realize', self._on_realize_position)

        # Always on top - YouTube PiP tarzı
        # Window realize olduğunda X11 hints ayarlanacak
        self.connect('realize', self._on_realize)

        # Title bar YOK - custom modern tasarım
        self.set_decorated(False)
        self.set_title("Rutinio Timer")

        # Focus tracking - her 500ms'de kendini öne getir
        GLib.timeout_add(500, self._keep_on_top)
        self._xlib_display = None
        self._xlib_window = None

        # Pozisyon takibi - her 2 saniyede pozisyonu kaydet
        GLib.timeout_add(2000, self._save_position)
        self._last_saved_x = None
        self._last_saved_y = None

        # Ana container
        self.main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        self.set_child(self.main_box)

        # UI bileşenleri
        self._build_ui()

        # Timer callbacks
        self.timer_engine.set_on_tick_callback(self._on_timer_tick)
        self.timer_engine.set_on_phase_complete_callback(self._on_phase_complete)
        self.timer_engine.set_on_phase_change_callback(self._on_phase_change)

        # İlk render
        self._update_ui_for_phase()

        # CSS style
        self._apply_css_for_phase()

    def _on_realize_position(self, widget):
        """Pencereyi kayıtlı pozisyona veya sağ üst köşeye konumlandır"""
        try:
            from Xlib import display as xdisplay
            import json
            import os

            surface = self.get_surface()
            if surface and hasattr(surface, 'get_xid'):
                xid = surface.get_xid()
                d = xdisplay.Display()
                window = d.create_resource_object('window', xid)

                # Kayıtlı pozisyonu kontrol et
                config_file = os.path.expanduser("~/.config/rutinio/popup_position.json")
                saved_x = None
                saved_y = None

                if os.path.exists(config_file):
                    try:
                        with open(config_file, 'r') as f:
                            data = json.load(f)
                            saved_x = data.get('x')
                            saved_y = data.get('y')
                            print(f"📍 Kayıtlı pozisyon bulundu: {saved_x}, {saved_y}")
                    except:
                        pass

                # Eğer kayıtlı pozisyon varsa onu kullan, yoksa sağ üst köşe
                if saved_x is not None and saved_y is not None:
                    x = saved_x
                    y = saved_y
                else:
                    # Ekran boyutunu al - default sağ üst köşe
                    screen = d.screen()
                    screen_width = screen.width_in_pixels
                    win_width = 275
                    x = screen_width - win_width - 20
                    y = 20
                    print(f"📍 Kayıtlı pozisyon yok, sağ üst köşe kullanılıyor")

                # Pencereyi konumlandır
                window.configure(x=x, y=y)
                d.flush()

                print(f"✅ Popup konumlandırıldı: {x}, {y}")
        except Exception as e:
            print(f"⚠️  Pozisyon ayarlama hatası: {e}")

    def _on_realize(self, widget):
        """Pencere realize olduğunda - Python-Xlib ile always on top ayarla"""
        surface = self.get_surface()
        if surface and hasattr(surface, 'get_xid'):
            xid = surface.get_xid()
            print(f"🪟 Popup Window XID: {xid}")

            try:
                # Python-Xlib ile direkt X11 API kullan
                from Xlib import X, display, Xatom
                from Xlib.protocol import event

                # X11 display'e bağlan
                d = display.Display()

                # Window objesini al
                window = d.create_resource_object('window', xid)

                # Atom'ları al
                _NET_WM_STATE = d.intern_atom('_NET_WM_STATE')
                _NET_WM_STATE_ABOVE = d.intern_atom('_NET_WM_STATE_ABOVE')
                _NET_WM_STATE_STAYS_ON_TOP = d.intern_atom('_NET_WM_STATE_STAYS_ON_TOP')
                _NET_WM_WINDOW_TYPE = d.intern_atom('_NET_WM_WINDOW_TYPE')
                _NET_WM_WINDOW_TYPE_UTILITY = d.intern_atom('_NET_WM_WINDOW_TYPE_UTILITY')

                # Window type'ı UTILITY yap (always on top için)
                window.change_property(
                    _NET_WM_WINDOW_TYPE,
                    Xatom.ATOM,
                    32,
                    [_NET_WM_WINDOW_TYPE_UTILITY]
                )

                # State'leri ekle - ABOVE ve STAYS_ON_TOP
                window.change_property(
                    _NET_WM_STATE,
                    Xatom.ATOM,
                    32,
                    [_NET_WM_STATE_ABOVE, _NET_WM_STATE_STAYS_ON_TOP]
                )
                print("✅ Window type: UTILITY, State: ABOVE + STAYS_ON_TOP")

                # ClientMessage ile window manager'a bildir - ABOVE
                data = [
                    1,  # _NET_WM_STATE_ADD
                    _NET_WM_STATE_ABOVE,
                    0,
                    1,  # source indication
                    0
                ]

                ev = event.ClientMessage(
                    window=window,
                    client_type=_NET_WM_STATE,
                    data=(32, data)
                )

                mask = (X.SubstructureRedirectMask | X.SubstructureNotifyMask)
                d.screen().root.send_event(ev, event_mask=mask)

                # ClientMessage ile window manager'a bildir - STAYS_ON_TOP
                data2 = [
                    1,  # _NET_WM_STATE_ADD
                    _NET_WM_STATE_STAYS_ON_TOP,
                    0,
                    1,  # source indication
                    0
                ]

                ev2 = event.ClientMessage(
                    window=window,
                    client_type=_NET_WM_STATE,
                    data=(32, data2)
                )

                d.screen().root.send_event(ev2, event_mask=mask)

                # Tüm değişiklikleri uygula
                d.sync()
                d.flush()

                # Window ve display'i sakla - keep_on_top için
                self._xlib_display = d
                self._xlib_window = window

                print("✅ Python-Xlib: Tüm always-on-top ayarları yapıldı!")

            except ImportError:
                print("⚠️  Python-Xlib yüklü değil!")
                print("   Kurulum: sudo apt-get install python3-xlib")
            except Exception as e:
                print(f"❌ Xlib hatası: {e}")
                import traceback
                traceback.print_exc()

    def _build_ui(self):
        """UI bileşenlerini oluştur"""
        self._build_top_bar()
        self._build_center_area()
        self._build_bottom_controls()

    def _build_top_bar(self):
        """Üst bar - emoji (sol üstte kare içinde) + başlık + kontroller"""
        top_bar = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        top_bar.set_margin_start(6)
        top_bar.set_margin_end(6)
        top_bar.set_margin_top(6)
        top_bar.set_margin_bottom(2)

        # Top bar'a drag gesture ekle - pencere taşıma için
        drag_gesture = Gtk.GestureDrag.new()
        drag_gesture.connect("drag-begin", self._on_drag_begin_simple)
        drag_gesture.connect("drag-update", self._on_drag_update_simple)
        top_bar.add_controller(drag_gesture)

        # Emoji - sol üstte kare içinde
        emoji_box = Gtk.Box()
        emoji_box.set_css_classes(["emoji-box"])
        self.phase_emoji_label = Gtk.Label(label="🟦")
        self.phase_emoji_label.set_css_classes(["phase-emoji-large"])
        emoji_box.append(self.phase_emoji_label)
        top_bar.append(emoji_box)

        # Aşama adı - ortada büyük
        self.phase_name_label = Gtk.Label(label="Hazırlık")
        self.phase_name_label.set_css_classes(["phase-name-large"])
        self.phase_name_label.set_hexpand(True)
        self.phase_name_label.set_halign(Gtk.Align.START)
        top_bar.append(self.phase_name_label)

        # Ayarlar butonu
        settings_btn = Gtk.Button(label="⚙")
        settings_btn.set_css_classes(["header-btn"])
        settings_btn.set_tooltip_text("Ayarları Aç")
        settings_btn.connect("clicked", self._on_settings_clicked)
        top_bar.append(settings_btn)

        # Close butonu - sağ üstte
        close_btn = Gtk.Button(label="×")
        close_btn.set_css_classes(["header-btn", "close-btn"])
        close_btn.connect("clicked", self._on_close_clicked)
        top_bar.append(close_btn)

        self.main_box.append(top_bar)

    def _build_center_area(self):
        """Merkez alan - başlık + büyük timer"""
        center_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        center_box.set_vexpand(True)
        center_box.set_valign(Gtk.Align.CENTER)
        center_box.set_margin_start(8)
        center_box.set_margin_end(8)
        center_box.set_margin_top(2)
        center_box.set_margin_bottom(2)

        # Başlık mesajı
        self.title_label = Gtk.Label(label="Zihnini ve ortamını hazırla")
        self.title_label.set_css_classes(["phase-title-new"])
        self.title_label.set_wrap(True)
        self.title_label.set_justify(Gtk.Justification.CENTER)
        center_box.append(self.title_label)

        # Timer - çok büyük
        self.timer_label = Gtk.Label(label="05:00")
        self.timer_label.set_css_classes(["timer-display-large"])
        center_box.append(self.timer_label)

        self.main_box.append(center_box)

    def _build_bottom_controls(self):
        """Alt kontroller - kompakt butonlar"""
        controls_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        controls_box.set_halign(Gtk.Align.CENTER)
        controls_box.set_margin_bottom(6)
        controls_box.set_margin_top(2)

        # Play/Pause butonu - çok büyük
        self.play_pause_btn = Gtk.Button(label="▶ Başlat")
        self.play_pause_btn.set_css_classes(["action-btn", "primary"])
        self.play_pause_btn.connect("clicked", self._on_play_pause_clicked)
        controls_box.append(self.play_pause_btn)

        # Skip butonu
        skip_btn = Gtk.Button(label="Geç")
        skip_btn.set_css_classes(["action-btn"])
        skip_btn.connect("clicked", self._on_skip_clicked)
        controls_box.append(skip_btn)

        # Reset butonu
        reset_btn = Gtk.Button(label="Yenile")
        reset_btn.set_css_classes(["action-btn"])
        reset_btn.connect("clicked", self._on_reset_clicked)
        controls_box.append(reset_btn)

        self.main_box.append(controls_box)

    def _update_ui_for_phase(self):
        """UI'ı mevcut aşamaya göre güncelle"""
        phase = self.timer_engine.get_current_phase()
        phase_info = PhaseInfo.get_info(phase)

        # Emoji ve isim
        self.phase_emoji_label.set_label(phase_info.get("emoji", ""))
        self.phase_name_label.set_label(phase_info.get("name_tr", ""))

        # Başlık ve timer güncelle
        self.title_label.set_label(phase_info.get("title", ""))
        self.timer_label.set_label(self.timer_engine.get_remaining_time_formatted())

    def _apply_css_for_phase(self):
        """Aşamaya özel CSS style uygula - Yeni Tasarım"""
        phase = self.timer_engine.get_current_phase()
        color = PhaseColors.get_hex(phase)

        css = f"""
        window {{
            background-color: {color};
            color: white;
            transition: background-color 0.6s ease;
        }}

        /* Emoji kutusu - sol üstte kare */
        .emoji-box {{
            min-width: 24px;
            min-height: 24px;
            background-color: rgba(0, 0, 0, 0.08);
            border-radius: 4px;
            padding: 4px;
        }}

        .phase-emoji-large {{
            font-size: 14px;
        }}

        /* Aşama adı - büyük ve belirgin */
        .phase-name-large {{
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 0.3px;
        }}

        /* Header butonları - küçük ve çok şeffaf */
        button.header-btn {{
            font-size: 10px;
            min-width: 20px;
            min-height: 20px;
            border-radius: 10px;
            background: rgba(0, 0, 0, 0.12);
            color: white;
            border: none;
        }}

        button.header-btn:hover {{
            background: rgba(0, 0, 0, 0.22);
        }}

        button.header-btn.close-btn {{
            font-size: 12px;
        }}

        /* Başlık - orta hizada */
        .phase-title-new {{
            font-size: 12px;
            font-weight: 400;
            opacity: 0.9;
        }}

        /* Timer - çok büyük */
        .timer-display-large {{
            font-size: 40px;
            font-weight: bold;
            font-family: monospace;
            letter-spacing: 1px;
        }}

        /* Aksiyon butonları - kompakt ve şeffaf */
        button.action-btn {{
            font-size: 8px;
            font-weight: 600;
            min-width: 50px;
            min-height: 24px;
            padding: 6px 12px;
            border-radius: 12px;
            background: rgba(0, 0, 0, 0.15);
            color: white;
            border: none;
        }}

        button.action-btn:hover {{
            background: rgba(0, 0, 0, 0.25);
        }}

        button.action-btn.primary {{
            background: rgba(0, 0, 0, 0.18);
        }}

        button.action-btn.primary:hover {{
            background: rgba(0, 0, 0, 0.3);
        }}
        """

        css_provider = Gtk.CssProvider()
        css_provider.load_from_data(css.encode())

        Gtk.StyleContext.add_provider_for_display(
            Gdk.Display.get_default(),
            css_provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

    # Timer Callbacks
    def _on_timer_tick(self, remaining_seconds: int):
        """Her saniye güncelleme"""
        self.timer_label.set_label(self.timer_engine.get_remaining_time_formatted())

    def _on_phase_complete(self, phase: Phase):
        """Aşama tamamlandı"""
        print(f"Aşama tamamlandı: {PhaseInfo.get_name(phase)}")

        # Ses bildirimi çal (ayarlardan kontrol)
        if self.settings and self.settings.get_sound_enabled():
            self._play_notification_sound()

    def _play_notification_sound(self):
        """Bildirim sesi çal"""
        try:
            import subprocess
            # Linux system bell - basit ve güvenilir
            subprocess.run(['paplay', '/usr/share/sounds/freedesktop/stereo/complete.oga'],
                          check=False, capture_output=True)
            print("🔔 Bildirim sesi çalındı")
        except Exception as e:
            # Ses çalamazsa sessizce devam et
            print(f"⚠️  Ses çalınamadı: {e}")

    def _on_phase_change(self, old_phase: Phase, new_phase: Phase):
        """Aşama değişti"""
        print(f"Aşama değişti: {PhaseInfo.get_name(old_phase)} -> {PhaseInfo.get_name(new_phase)}")
        self._update_ui_for_phase()
        self._apply_css_for_phase()

    # UI Event Handlers
    def _on_play_pause_clicked(self, button):
        """Play/Pause butonu"""
        if self.timer_engine.is_running and not self.timer_engine.is_paused:
            self.timer_engine.pause()
            self.play_pause_btn.set_label("▶ Başlat")
        elif self.timer_engine.is_running and self.timer_engine.is_paused:
            self.timer_engine.resume()
            self.play_pause_btn.set_label("⏸ Duraklat")
        else:
            self.timer_engine.start()
            self.play_pause_btn.set_label("⏸ Duraklat")

    def _on_skip_clicked(self, button):
        """Sonraki aşamaya geç"""
        self.timer_engine.skip_to_next_phase()
        if self.timer_engine.is_running:
            self.timer_engine.start()

    def _on_reset_clicked(self, button):
        """Sıfırla"""
        self.timer_engine.reset()
        self.timer_label.set_label(self.timer_engine.get_remaining_time_formatted())
        self.play_pause_btn.set_label("▶ Başlat")

    def _on_settings_clicked(self, button):
        """Ayarları aç"""
        # Ana pencereyi göster
        app = self.get_application()
        if app and hasattr(app, 'main_window') and app.main_window:
            app.main_window.present()

    def _on_minimize_clicked(self, button):
        """Minimize"""
        self.minimize()

    def _on_close_clicked(self, button):
        """Kapat - Akıllı davranış"""
        app = self.get_application()

        if app and hasattr(app, 'main_window') and app.main_window:
            main_win = app.main_window

            # Ana pencere destroyed olmadıysa (hala mevcut ise) restore et
            try:
                # Pencere hala mevcut mu kontrol et
                if main_win.get_surface():
                    # 1. Önce unminimize et (eğer minimize ise)
                    main_win.unminimize()

                    # 2. Sonra present ile öne getir
                    main_win.present()

                    # 3. En son popup'ı gizle
                    self.hide()
                else:
                    # Ana pencere kapatılmış, uygulamayı kapat
                    app.quit()
            except:
                # Pencere artık mevcut değil, uygulamayı kapat
                app.quit()
        else:
            # Ana pencere yok, uygulamayı kapat
            if app:
                app.quit()

    def _on_drag_begin_simple(self, gesture, x, y):
        """Drag başladı - başlangıç pozisyonunu kaydet"""
        try:
            from Xlib import display as xdisplay

            surface = self.get_surface()
            if not surface or not hasattr(surface, 'get_xid'):
                return

            xid = surface.get_xid()
            d = xdisplay.Display()
            window = d.create_resource_object('window', xid)

            # Mevcut pencere pozisyonunu al
            geom = window.get_geometry()
            self._drag_start_x = geom.x
            self._drag_start_y = geom.y

            # Mouse pointer başlangıç pozisyonunu al
            root = d.screen().root
            pointer = root.query_pointer()
            self._drag_mouse_start_x = pointer.root_x
            self._drag_mouse_start_y = pointer.root_y

            self._xlib_display = d
            self._xlib_window = window

        except Exception as e:
            print(f"❌ Drag begin hatası: {e}")

    def _on_drag_update_simple(self, gesture, offset_x, offset_y):
        """Drag devam ediyor - pencereyi taşı"""
        try:
            if not hasattr(self, '_xlib_window'):
                return

            # Mouse'un yeni pozisyonunu al
            root = self._xlib_display.screen().root
            pointer = root.query_pointer()

            # Delta hesapla
            delta_x = pointer.root_x - self._drag_mouse_start_x
            delta_y = pointer.root_y - self._drag_mouse_start_y

            # Yeni pencere pozisyonunu hesapla
            new_x = self._drag_start_x + delta_x
            new_y = self._drag_start_y + delta_y

            # Pencereyi taşı
            self._xlib_window.configure(x=new_x, y=new_y)
            self._xlib_display.flush()

        except Exception as e:
            print(f"❌ Drag update hatası: {e}")

    def _keep_on_top(self):
        """Her 500ms'de pencereyi öne getir - agresif always-on-top"""
        try:
            if self._xlib_window and self._xlib_display:
                from Xlib import X
                from Xlib.protocol import event

                _NET_WM_STATE = self._xlib_display.intern_atom('_NET_WM_STATE')
                _NET_WM_STATE_ABOVE = self._xlib_display.intern_atom('_NET_WM_STATE_ABOVE')

                # Her seferinde ABOVE state'ini yeniden uygula
                data = [
                    1,  # _NET_WM_STATE_ADD
                    _NET_WM_STATE_ABOVE,
                    0,
                    1,
                    0
                ]

                ev = event.ClientMessage(
                    window=self._xlib_window,
                    client_type=_NET_WM_STATE,
                    data=(32, data)
                )

                mask = X.SubstructureRedirectMask | X.SubstructureNotifyMask
                self._xlib_display.screen().root.send_event(ev, event_mask=mask)
                self._xlib_display.flush()

        except Exception as e:
            pass  # Sessizce hatayı yoksay

        return True  # Timer'ı devam ettir

    def _save_position(self):
        """Mevcut pencere pozisyonunu kaydet"""
        try:
            if self._xlib_window and self._xlib_display:
                import json
                import os

                # Mevcut pencere pozisyonunu al
                geom = self._xlib_window.get_geometry()
                current_x = geom.x
                current_y = geom.y

                # Eğer pozisyon değiştiyse kaydet
                if current_x != self._last_saved_x or current_y != self._last_saved_y:
                    # Config klasörünü oluştur
                    config_dir = os.path.expanduser("~/.config/rutinio")
                    os.makedirs(config_dir, exist_ok=True)

                    # Pozisyonu kaydet
                    config_file = os.path.join(config_dir, "popup_position.json")
                    data = {'x': current_x, 'y': current_y}

                    with open(config_file, 'w') as f:
                        json.dump(data, f)

                    self._last_saved_x = current_x
                    self._last_saved_y = current_y
                    print(f"💾 Pozisyon kaydedildi: {current_x}, {current_y}")

        except Exception as e:
            pass  # Sessizce hatayı yoksay

        return True  # Timer'ı devam ettir
