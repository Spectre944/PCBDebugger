"""
Теми інтерфейсу (темна / світла / як у системі).

Як це працює:
  * DARK / LIGHT — палітри кольорів (токени). Усі кольори програми беруться
    звідси, жодних "#..." у віджетах.
  * assets/styles/app.qss — шаблон стилю з $-змінними; ThemeManager
    підставляє в нього токени поточної теми і ставить на QApplication.
  * ThemeManager.theme_changed — сигнал для коду, який малює кольори сам
    (модель дерева, іконки кнопок, лог).

Використання:
    theme = ThemeManager.instance()
    theme.apply("dark")          # "dark" | "light" | "system"
    theme.color("danger")        # -> QColor
    theme.icon("play-fill")      # -> QIcon кольору тексту теми
"""

from __future__ import annotations

import os
import tempfile
from string import Template

from PySide6.QtCore import QObject, Qt, Signal, QByteArray, QSize
from PySide6.QtGui import QColor, QGuiApplication, QIcon, QPainter, QPalette, QPixmap
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import QApplication, QWidget

from backend.paths import resource_path


# --------------------------------------------------------------------------- #
#  Палітри
# --------------------------------------------------------------------------- #

DARK = {
    "window":          "#101218",
    "surface":         "#181b23",
    "surface_alt":     "#1f232d",
    "surface_hover":   "#262b37",
    "border":          "#272c38",
    "border_strong":   "#343a49",
    "text":            "#e6e8ee",
    "text_muted":      "#8b93a7",
    "text_disabled":   "#566074",
    "accent":          "#4c8dff",
    "accent_hover":    "#6ba1ff",
    "accent_pressed":  "#3a76e0",
    "accent_text":     "#ffffff",
    "accent_soft":     "#1f3157",
    "selection":       "#24395f",
    "selection_text":  "#ffffff",
    "success":         "#3ecf8e",
    "success_soft":    "#163428",
    "danger":          "#f0616d",
    "danger_soft":     "#3a1d22",
    "warning":         "#f5b041",
    "warning_soft":    "#3a2e15",
    "info":            "#5aa9ff",
    "info_soft":       "#1a2d47",
    "current_step":    "#3a3420",   # фон рядка, на якому стоїть раннер
    "current_marker":  "#f5c542",   # трикутник "сюди дійшов раннер"
    "log_bg":          "#0c0e13",
    "scrollbar":       "#343a49",
    "scrollbar_hover": "#4a5266",
}

LIGHT = {
    "window":          "#f2f4f7",
    "surface":         "#ffffff",
    "surface_alt":     "#f6f7f9",
    "surface_hover":   "#eceff4",
    "border":          "#e1e4ea",
    "border_strong":   "#cfd4dd",
    "text":            "#1b2030",
    "text_muted":      "#636b7e",
    "text_disabled":   "#a6adbb",
    "accent":          "#2563eb",
    "accent_hover":    "#1d55d4",
    "accent_pressed":  "#1946b3",
    "accent_text":     "#ffffff",
    "accent_soft":     "#e0eaff",
    "selection":       "#d6e4ff",
    "selection_text":  "#0f1730",
    "success":         "#14925a",
    "success_soft":    "#dcf5e9",
    "danger":          "#d92d3a",
    "danger_soft":     "#fde3e5",
    "warning":         "#b86e00",
    "warning_soft":    "#fff0d4",
    "info":            "#1d6fd8",
    "info_soft":       "#e0eeff",
    "current_step":    "#fff3cf",
    "current_marker":  "#d99a00",
    "log_bg":          "#fbfcfd",
    "scrollbar":       "#c9ced8",
    "scrollbar_hover": "#a9b0be",
}

PALETTES = {"dark": DARK, "light": LIGHT}

THEME_TITLES = {
    "system": "Як у системі",
    "dark": "Темна",
    "light": "Світла",
}

FONT_FAMILY = "Giga Sans"
MONO_FAMILY = "Consolas"  # на Windows є завжди; інакше Qt підбере моноширинний
FONT_SIZES = {
    "font_size": "10pt",
    "font_size_small": "9pt",
    "font_size_large": "13pt",
    "font_size_mono": "9.5pt",
}

ICONS_DIR = ("icons", "svg", "bs5")


def _render_svg(svg_text: str, size: int) -> QPixmap:
    """SVG -> pixmap з урахуванням HiDPI."""
    app = QGuiApplication.instance()
    ratio = app.devicePixelRatio() if app else 1.0
    pixmap = QPixmap(int(size * ratio), int(size * ratio))
    pixmap.fill(Qt.transparent)
    painter = QPainter(pixmap)
    QSvgRenderer(QByteArray(svg_text.encode("utf-8"))).render(painter)
    painter.end()
    pixmap.setDevicePixelRatio(ratio)
    return pixmap


class ThemeManager(QObject):
    """Одна на програму; доступ через ThemeManager.instance()."""

    # Фактично застосована тема: "dark" | "light"
    theme_changed = Signal(str)

    _instance: "ThemeManager | None" = None

    @classmethod
    def instance(cls) -> "ThemeManager":
        if cls._instance is None:
            cls._instance = ThemeManager()
        return cls._instance

    def __init__(self):
        super().__init__()
        self._mode = "system"     # вибір користувача
        self._resolved = "dark"   # що реально застосовано
        self._colors = dict(DARK)
        self._svg_cache: dict[str, str] = {}
        self._tmp_dir = tempfile.mkdtemp(prefix="pcbdebugger_theme_")

        with open(resource_path("styles", "app.qss"), encoding="utf-8") as f:
            self._qss_template = Template(f.read())

        hints = QGuiApplication.styleHints()
        if hasattr(hints, "colorSchemeChanged"):
            hints.colorSchemeChanged.connect(self._on_system_scheme_changed)

    # ------------------------------------------------------------------ #
    #  Публічний API
    # ------------------------------------------------------------------ #

    @property
    def mode(self) -> str:
        return self._mode

    @property
    def resolved(self) -> str:
        return self._resolved

    @property
    def is_dark(self) -> bool:
        return self._resolved == "dark"

    def color(self, token: str) -> QColor:
        return QColor(self._colors[token])

    def hex(self, token: str) -> str:
        return self._colors[token]

    def apply(self, mode: str) -> None:
        """Застосувати тему: "dark" | "light" | "system"."""
        if mode not in THEME_TITLES:
            mode = "system"
        self._mode = mode
        self._resolved = self._resolve(mode)
        self._colors = dict(PALETTES[self._resolved])

        app = QApplication.instance()
        app.setStyle("Fusion")  # однаковий вигляд на всіх ОС, коректно фарбується
        app.setPalette(self._build_palette())
        app.setStyleSheet(self._build_qss())

        self.theme_changed.emit(self._resolved)

    def icon(self, name: str, token: str = "text", size: int = 18) -> QIcon:
        """Іконка Bootstrap (assets/icons/svg/bs5/<name>.svg) кольору токена.
        Для disabled-стану автоматично додається приглушений варіант."""
        icon = QIcon()
        icon.addPixmap(self._pixmap(name, self.hex(token), size), QIcon.Normal)
        icon.addPixmap(self._pixmap(name, self.hex("text_disabled"), size), QIcon.Disabled)
        return icon

    @staticmethod
    def repolish(widget: QWidget) -> None:
        """Перечитати QSS після зміни dynamic property."""
        style = widget.style()
        style.unpolish(widget)
        style.polish(widget)
        widget.update()

    # ------------------------------------------------------------------ #
    #  Внутрішнє
    # ------------------------------------------------------------------ #

    def _resolve(self, mode: str) -> str:
        if mode != "system":
            return mode
        hints = QGuiApplication.styleHints()
        scheme = hints.colorScheme() if hasattr(hints, "colorScheme") else None
        return "light" if scheme == Qt.ColorScheme.Light else "dark"

    def _on_system_scheme_changed(self, *_):
        if self._mode == "system" and self._resolve("system") != self._resolved:
            self.apply("system")

    def _svg(self, name: str) -> str:
        if name not in self._svg_cache:
            with open(resource_path(*ICONS_DIR, f"{name}.svg"), encoding="utf-8") as f:
                self._svg_cache[name] = f.read()
        return self._svg_cache[name]

    def _pixmap(self, name: str, color: str, size: int) -> QPixmap:
        return _render_svg(self._svg(name).replace("currentColor", color), size)

    def _icon_file(self, name: str, token: str) -> str:
        """Іконка у файлі для url(...) в QSS (стрілка комбобокса тощо)."""
        color = self.hex(token)
        path = os.path.join(self._tmp_dir, f"{name}_{color.lstrip('#')}.svg")
        if not os.path.exists(path):
            svg = self._svg(name).replace("currentColor", color)
            with open(path, "w", encoding="utf-8") as f:
                f.write(svg)
        return path.replace("\\", "/")

    def _build_qss(self) -> str:
        values = dict(self._colors)
        values.update(FONT_SIZES)
        values["font_family"] = FONT_FAMILY
        values["mono_family"] = MONO_FAMILY
        values["icon_chevron"] = self._icon_file("chevron-down", "text_muted")
        values["icon_chevron_disabled"] = self._icon_file("chevron-down", "text_disabled")
        values["icon_check"] = self._icon_file("check-lg", "accent")
        return self._qss_template.safe_substitute(values)

    def _build_palette(self) -> QPalette:
        c = self.color
        p = QPalette()
        p.setColor(QPalette.Window, c("window"))
        p.setColor(QPalette.WindowText, c("text"))
        p.setColor(QPalette.Base, c("surface"))
        p.setColor(QPalette.AlternateBase, c("surface_alt"))
        p.setColor(QPalette.ToolTipBase, c("surface"))
        p.setColor(QPalette.ToolTipText, c("text"))
        p.setColor(QPalette.PlaceholderText, c("text_muted"))
        p.setColor(QPalette.Text, c("text"))
        p.setColor(QPalette.Button, c("surface_alt"))
        p.setColor(QPalette.ButtonText, c("text"))
        p.setColor(QPalette.BrightText, c("danger"))
        p.setColor(QPalette.Highlight, c("selection"))
        p.setColor(QPalette.HighlightedText, c("selection_text"))
        p.setColor(QPalette.Link, c("accent"))
        p.setColor(QPalette.Mid, c("border_strong"))
        p.setColor(QPalette.Midlight, c("border"))
        p.setColor(QPalette.Dark, c("border_strong"))
        p.setColor(QPalette.Shadow, QColor(0, 0, 0, 80))
        for role in (QPalette.WindowText, QPalette.Text, QPalette.ButtonText):
            p.setColor(QPalette.Disabled, role, c("text_disabled"))
        return p
