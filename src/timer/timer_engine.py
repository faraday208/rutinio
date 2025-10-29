"""
Rutinio - Timer Engine
Geri sayım mantığı ve timer yönetimi
"""

import time
from typing import Callable, Optional
from gi.repository import GLib

from src.timer.phases import Phase, PhaseInfo


class TimerEngine:
    """
    Timer Engine - Geri sayım ve durum yönetimi
    """

    def __init__(self, settings=None):
        self.current_phase: Phase = Phase.PREPARATION
        self.is_running: bool = False
        self.is_paused: bool = False
        self.settings = settings

        # Timer süreleri (dakika cinsinden)
        self.phase_durations: dict = {
            Phase.PREPARATION: PhaseInfo.get_default_duration(Phase.PREPARATION),
            Phase.FOCUS: PhaseInfo.get_default_duration(Phase.FOCUS),
            Phase.REVIEW: PhaseInfo.get_default_duration(Phase.REVIEW),
            Phase.BREAK: PhaseInfo.get_default_duration(Phase.BREAK),
        }

        # Başlangıçta mevcut aşamanın süresini ayarla
        self.remaining_seconds: int = self.phase_durations[self.current_phase] * 60

        # Callbacks
        self.on_tick_callback: Optional[Callable] = None
        self.on_phase_complete_callback: Optional[Callable] = None
        self.on_phase_change_callback: Optional[Callable] = None

        # GLib timer source id
        self._timer_source_id: Optional[int] = None

        # İstatistikler
        self.cycles_completed: int = 0
        self.total_focus_time: int = 0  # dakika

    def set_phase_duration(self, phase: Phase, minutes: int):
        """Aşama süresini ayarla (dakika)"""
        if 1 <= minutes <= 60:
            self.phase_durations[phase] = minutes

            # Eğer bu aşama şu anda aktifse ve timer çalışmıyorsa, remaining_seconds'ı güncelle
            if phase == self.current_phase and not self.is_running:
                self.remaining_seconds = minutes * 60

    def get_phase_duration(self, phase: Phase) -> int:
        """Aşama süresini al (dakika)"""
        return self.phase_durations.get(phase, 5)

    def set_on_tick_callback(self, callback: Callable):
        """Her saniye çağrılacak callback"""
        self.on_tick_callback = callback

    def set_on_phase_complete_callback(self, callback: Callable):
        """Aşama tamamlandığında çağrılacak callback"""
        self.on_phase_complete_callback = callback

    def set_on_phase_change_callback(self, callback: Callable):
        """Aşama değiştiğinde çağrılacak callback"""
        self.on_phase_change_callback = callback

    def start(self):
        """Timer'ı başlat"""
        if not self.is_running:
            self.is_running = True
            self.is_paused = False

            # Eğer remaining_seconds sıfırsa veya negatifse, mevcut aşamanın süresini ayarla
            if self.remaining_seconds <= 0:
                self.remaining_seconds = self.phase_durations[self.current_phase] * 60

                # UI'ı hemen güncelle
                if self.on_tick_callback:
                    self.on_tick_callback(self.remaining_seconds)

            # GLib timeout ile timer başlat
            if self._timer_source_id is None:
                self._timer_source_id = GLib.timeout_add(1000, self._on_timer_tick)

    def pause(self):
        """Timer'ı duraklat"""
        self.is_paused = True

    def resume(self):
        """Timer'ı devam ettir"""
        if self.is_running and self.is_paused:
            self.is_paused = False

    def stop(self):
        """Timer'ı durdur ve sıfırla"""
        self.is_running = False
        self.is_paused = False
        self.remaining_seconds = 0

        if self._timer_source_id is not None:
            GLib.source_remove(self._timer_source_id)
            self._timer_source_id = None

    def reset(self):
        """Timer'ı sıfırla (mevcut aşamayı yeniden başlat)"""
        self.stop()
        self.remaining_seconds = self.phase_durations[self.current_phase] * 60

        # UI'ı güncelle
        if self.on_tick_callback:
            self.on_tick_callback(self.remaining_seconds)

    def skip_to_next_phase(self):
        """Sonraki aşamaya geç"""
        old_phase = self.current_phase
        self.current_phase = PhaseInfo.get_next_phase(self.current_phase)
        self.remaining_seconds = self.phase_durations[self.current_phase] * 60

        # Döngü tamamlandı mı kontrol et (BREAK'ten PREPARATION'a geçiş)
        if old_phase == Phase.BREAK and self.current_phase == Phase.PREPARATION:
            self.cycles_completed += 1

        # Odak süresi istatistiği
        if old_phase == Phase.FOCUS:
            self.total_focus_time += self.phase_durations[Phase.FOCUS]

        # Callback çağır
        if self.on_phase_change_callback:
            self.on_phase_change_callback(old_phase, self.current_phase)

    def set_phase(self, phase: Phase):
        """Belirli bir aşamaya geç"""
        if phase != self.current_phase:
            old_phase = self.current_phase
            self.current_phase = phase
            self.remaining_seconds = self.phase_durations[phase] * 60

            if self.on_phase_change_callback:
                self.on_phase_change_callback(old_phase, self.current_phase)

    def _on_timer_tick(self) -> bool:
        """
        GLib timer callback - her saniye çağrılır
        Returns: True (timer devam etsin), False (timer dursun)
        """
        if not self.is_running:
            self._timer_source_id = None
            return False

        if self.is_paused:
            return True

        # Geri sayım
        if self.remaining_seconds > 0:
            self.remaining_seconds -= 1

            # Tick callback'i çağır
            if self.on_tick_callback:
                self.on_tick_callback(self.remaining_seconds)

        # Süre bitti mi?
        if self.remaining_seconds == 0:
            self._on_phase_complete()

        return True

    def _on_phase_complete(self):
        """Aşama tamamlandığında çağrılır"""
        # Callback çağır
        if self.on_phase_complete_callback:
            self.on_phase_complete_callback(self.current_phase)

        # Otomatik geçiş kontrolü
        auto_advance = True
        if self.settings:
            auto_advance = self.settings.get_auto_advance()

        if auto_advance:
            # Otomatik olarak sonraki aşamaya geç ve başlat
            self.skip_to_next_phase()
            self.start()
            print(f"⏭️  Otomatik geçiş: {PhaseInfo.get_name(self.current_phase)}")
        else:
            # Durdur, kullanıcı manuel başlatacak
            self.stop()

    def get_remaining_time(self) -> tuple:
        """
        Kalan süreyi (dakika, saniye) tuple olarak döndür
        Returns: (minutes, seconds)
        """
        minutes = self.remaining_seconds // 60
        seconds = self.remaining_seconds % 60
        return (minutes, seconds)

    def get_remaining_time_formatted(self) -> str:
        """
        Kalan süreyi formatlanmış string olarak döndür
        Returns: "MM:SS"
        """
        minutes, seconds = self.get_remaining_time()
        return f"{minutes:02d}:{seconds:02d}"

    def get_progress_percentage(self) -> float:
        """
        Mevcut aşamanın tamamlanma yüzdesini döndür (0.0 - 1.0)
        """
        total_seconds = self.phase_durations[self.current_phase] * 60
        if total_seconds == 0:
            return 1.0
        elapsed_seconds = total_seconds - self.remaining_seconds
        return elapsed_seconds / total_seconds

    def get_current_phase(self) -> Phase:
        """Mevcut aşamayı döndür"""
        return self.current_phase

    def get_state_info(self) -> dict:
        """Timer durumu hakkında detaylı bilgi döndür"""
        return {
            "phase": self.current_phase,
            "phase_name": PhaseInfo.get_name(self.current_phase),
            "remaining_seconds": self.remaining_seconds,
            "remaining_formatted": self.get_remaining_time_formatted(),
            "is_running": self.is_running,
            "is_paused": self.is_paused,
            "progress": self.get_progress_percentage(),
            "cycles_completed": self.cycles_completed,
            "total_focus_time": self.total_focus_time
        }
