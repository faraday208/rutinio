"""
Rutinio - Renk Tanımlamaları
Aşama renkleri ve tema renkleri
"""

from src.timer.phases import Phase, PhaseInfo


class PhaseColors:
    """Aşama renkleri - PhaseInfo'dan alınır"""

    @staticmethod
    def get_hex(phase: Phase) -> str:
        """Hex formatında renk (#RRGGBB)"""
        return PhaseInfo.get_color(phase)

    @staticmethod
    def get_rgb(phase: Phase) -> tuple:
        """RGB formatında renk (0-255, 0-255, 0-255)"""
        return PhaseInfo.get_color_rgb(phase)

    @staticmethod
    def get_rgba_normalized(phase: Phase, alpha: float = 1.0) -> tuple:
        """Normalize edilmiş RGBA (0.0-1.0, 0.0-1.0, 0.0-1.0, 0.0-1.0)"""
        return PhaseInfo.get_color_rgba_normalized(phase, alpha)

    @staticmethod
    def get_css_background(phase: Phase) -> str:
        """CSS background color string"""
        return f"background-color: {PhaseInfo.get_color(phase)};"


class ThemeColors:
    """Tema renkleri (Light/Dark)"""

    LIGHT_THEME = {
        "background": "#FFFFFF",
        "surface": "#F5F5F5",
        "text": "#212121",
        "text_secondary": "#757575",
        "border": "#E0E0E0",
        "accent": "#5B9BD5"
    }

    DARK_THEME = {
        "background": "#1E1E1E",
        "surface": "#2D2D2D",
        "text": "#FFFFFF",
        "text_secondary": "#B0B0B0",
        "border": "#404040",
        "accent": "#5B9BD5"
    }

    @classmethod
    def get_theme(cls, theme: str = "light") -> dict:
        """Tema renklerini döndür"""
        if theme == "dark":
            return cls.DARK_THEME
        return cls.LIGHT_THEME

    @classmethod
    def get_color(cls, color_name: str, theme: str = "light") -> str:
        """Belirli bir rengi döndür"""
        theme_colors = cls.get_theme(theme)
        return theme_colors.get(color_name, "#000000")


class AnimationColors:
    """Animasyon için renk geçişleri"""

    @staticmethod
    def interpolate_rgb(color1: tuple, color2: tuple, factor: float) -> tuple:
        """
        İki RGB renk arasında interpolasyon yap
        factor: 0.0 (color1) ile 1.0 (color2) arası
        """
        r1, g1, b1 = color1
        r2, g2, b2 = color2

        r = int(r1 + (r2 - r1) * factor)
        g = int(g1 + (g2 - g1) * factor)
        b = int(b1 + (b2 - b1) * factor)

        return (r, g, b)

    @staticmethod
    def rgb_to_hex(rgb: tuple) -> str:
        """RGB tuple'ı hex string'e çevir"""
        r, g, b = rgb
        return f"#{r:02X}{g:02X}{b:02X}"

    @staticmethod
    def get_transition_colors(from_phase: Phase, to_phase: Phase, steps: int = 20) -> list:
        """
        İki aşama arasında yumuşak renk geçişi için ara renkler oluştur
        Returns: List of hex color strings
        """
        color1 = PhaseInfo.get_color_rgb(from_phase)
        color2 = PhaseInfo.get_color_rgb(to_phase)

        colors = []
        for i in range(steps):
            factor = i / (steps - 1)
            rgb = AnimationColors.interpolate_rgb(color1, color2, factor)
            colors.append(AnimationColors.rgb_to_hex(rgb))

        return colors
