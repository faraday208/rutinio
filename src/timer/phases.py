"""
Rutinio - Timer Aşamaları (Phases)
Her aşamanın tanımları, renkleri ve özellikleri
"""

from enum import Enum


class Phase(Enum):
    """Timer aşamaları"""
    PREPARATION = "preparation"
    FOCUS = "focus"
    REVIEW = "review"
    BREAK = "break"


class PhaseInfo:
    """Aşama bilgileri ve özellikleri"""

    PHASES = {
        Phase.PREPARATION: {
            "name_tr": "Hazırlık",
            "name_en": "Preparation",
            "emoji": "🟦",
            "title": "Zihnini ve ortamını hazırla",
            "color": "#5B9BD5",
            "color_rgb": (91, 155, 213),
            "duration_default": 5,  # dakika
            "brain_mode": "Alfa",
            "emotion": "Sakinlik, soğukkanlılık",
            "suggestions": [
                "Ortamı düzenle",
                "Müziğini seç",
                "Su al",
                "Telefonu uzaklaştır",
                "Derin nefes al"
            ]
        },
        Phase.FOCUS: {
            "name_tr": "Odak Bloğu",
            "name_en": "Focus Block",
            "emoji": "🟩",
            "title": "Şimdi sadece bir işi yap",
            "color": "#70AD47",
            "color_rgb": (112, 173, 71),
            "duration_default": 25,  # dakika
            "brain_mode": "Beta",
            "emotion": "Denge, üretkenlik",
            "motivation_quotes": [
                "Sadece şu anı yönet",
                "Bir satır daha, bir adım daha",
                "Dikkatini ver, zaman seninle",
                "Şu an, tek işin bu",
                "Sessizlik en iyi arkadaşın"
            ]
        },
        Phase.REVIEW: {
            "name_tr": "Mini Değerlendirme",
            "name_en": "Mini Review",
            "emoji": "🟧",
            "title": "Ne yaptığını fark et",
            "color": "#FFA500",
            "color_rgb": (255, 165, 0),
            "duration_default": 5,  # dakika
            "brain_mode": "Gamma",
            "emotion": "Tatmin, farkındalık",
            "questions": [
                "Ne yaptın?",
                "En çok zorlandığın şey neydi?",
                "Bir sonraki adım ne olacak?"
            ]
        },
        Phase.BREAK: {
            "name_tr": "Mola",
            "name_en": "Break",
            "emoji": "🟣",
            "title": "Zihnini serbest bırak",
            "color": "#B565D8",
            "color_rgb": (181, 101, 216),
            "duration_default": 10,  # dakika
            "brain_mode": "Alfa/Theta",
            "emotion": "Yenilenme, keyif",
            "suggestions": [
                "Bir bardak su iç",
                "Pencereyi aç",
                "Kalk, biraz yürü",
                "Gözlerini dinlendir",
                "Hafif gerinin"
            ]
        }
    }

    @classmethod
    def get_info(cls, phase: Phase) -> dict:
        """Belirli bir aşamanın bilgilerini döndür"""
        return cls.PHASES.get(phase, {})

    @classmethod
    def get_name(cls, phase: Phase, lang: str = "tr") -> str:
        """Aşama adını döndür"""
        info = cls.get_info(phase)
        return info.get(f"name_{lang}", info.get("name_tr", ""))

    @classmethod
    def get_color(cls, phase: Phase) -> str:
        """Aşama rengini hex formatında döndür"""
        info = cls.get_info(phase)
        return info.get("color", "#000000")

    @classmethod
    def get_color_rgb(cls, phase: Phase) -> tuple:
        """Aşama rengini RGB formatında döndür (0-255)"""
        info = cls.get_info(phase)
        return info.get("color_rgb", (0, 0, 0))

    @classmethod
    def get_color_rgba_normalized(cls, phase: Phase, alpha: float = 1.0) -> tuple:
        """Aşama rengini normalize edilmiş RGBA formatında döndür (0.0-1.0)"""
        r, g, b = cls.get_color_rgb(phase)
        return (r / 255.0, g / 255.0, b / 255.0, alpha)

    @classmethod
    def get_default_duration(cls, phase: Phase) -> int:
        """Aşamanın varsayılan süresini dakika cinsinden döndür"""
        info = cls.get_info(phase)
        return info.get("duration_default", 5)

    @classmethod
    def get_next_phase(cls, current_phase: Phase) -> Phase:
        """Sonraki aşamayı döndür (döngüsel)"""
        cycle = [Phase.PREPARATION, Phase.FOCUS, Phase.REVIEW, Phase.BREAK]
        current_index = cycle.index(current_phase)
        next_index = (current_index + 1) % len(cycle)
        return cycle[next_index]
