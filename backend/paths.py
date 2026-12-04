"""
Шляхи до файлів програми — однаково працюють і з вихідних кодів, і з exe.

* resource_path() — read-only ресурси (assets/: шрифти, іконки, стилі,
  переклади). У зібраному exe (PyInstaller) вони лежать у sys._MEIPASS.
* config_path()   — файли config/ (налаштування, сценарій, карти nets).
  Вони мають бути редагованими, тому в exe беруться з теки config/ поруч
  із PCBDebugger.exe. Якщо файлу там немає — копіюється дефолтний із
  комплекту збірки.

Всі шляхи абсолютні, тож програма не залежить від поточної робочої теки
(ярлик, запуск з іншої папки тощо).
"""

from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path

FROZEN = getattr(sys, "frozen", False)

# Корінь вихідних кодів (тека з main.py)
_SOURCE_ROOT = Path(__file__).resolve().parent.parent

# Куди PyInstaller розпакував ресурси (onefile) / де вони лежать (onedir)
BUNDLE_DIR = Path(getattr(sys, "_MEIPASS", _SOURCE_ROOT))

# Тека, де лежить exe (або корінь проєкту при запуску з коду)
APP_DIR = Path(sys.executable).resolve().parent if FROZEN else _SOURCE_ROOT

CONFIG_DIR = APP_DIR / "config"


def resource_path(*parts: str) -> str:
    """Абсолютний шлях до ресурсу з assets/."""
    return str(BUNDLE_DIR.joinpath("assets", *parts))


def config_path(name: str) -> str:
    """
    Абсолютний шлях до файлу в config/.

    У зібраній програмі, якщо файлу ще немає поруч з exe, він копіюється
    з дефолтного комплекту, щоб користувач міг його редагувати.
    """
    target = CONFIG_DIR / name

    if FROZEN and not target.exists():
        default = BUNDLE_DIR / "config" / name
        if default.exists():
            try:
                CONFIG_DIR.mkdir(parents=True, exist_ok=True)
                shutil.copy2(default, target)
            except OSError:
                # Немає прав на запис поруч з exe — читаємо дефолтний
                return str(default)

    return str(target)
