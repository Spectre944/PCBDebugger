# -*- mode: python ; coding: utf-8 -*-
#
# Збірка PCB Debugger в exe (PyInstaller):
#     pyinstaller pcbdebugger.spec --noconfirm
# або просто запустити build.bat.
#
# Результат: dist/PCBDebugger/PCBDebugger.exe (+ тека _internal/).
# Переносити треба всю теку dist/PCBDebugger.
#
# Режим "onedir" (тека, а не один файл) обрано свідомо:
#   * швидкий старт (onefile щоразу розпаковує ~100 МБ у %TEMP%);
#   * менше хибних спрацювань антивірусів;
#   * config/ лежить поруч з exe і його можна редагувати.

from PyInstaller.utils.hooks import collect_submodules

block_cipher = None

# Ресурси, які читаються з диска (див. backend/paths.py)
datas = [
    ("assets/styles/app.qss", "assets/styles"),
    ("assets/fonts", "assets/fonts"),
    ("assets/icons/svg/bs5", "assets/icons/svg/bs5"),
    ("assets/icons/svg/custom", "assets/icons/svg/custom"),
    ("assets/locale/qtbase_uk.qm", "assets/locale"),
    # Дефолтні конфіги: при першому запуску копіюються в config/ поруч з exe
    ("config", "config"),
]

# kipy (KiCad IPC API) генерує protobuf-модулі динамічно — підбираємо всі
hiddenimports = collect_submodules("kipy")

# Модулі Qt, які програма не використовує: мінус ~150 МБ у збірці
excludes = [
    "tkinter",
    "PySide6.QtWebEngineCore", "PySide6.QtWebEngineWidgets", "PySide6.QtWebEngineQuick",
    "PySide6.QtWebChannel", "PySide6.QtWebSockets",
    "PySide6.Qt3DCore", "PySide6.Qt3DRender", "PySide6.Qt3DExtras", "PySide6.Qt3DInput",
    "PySide6.Qt3DLogic", "PySide6.Qt3DAnimation",
    "PySide6.QtQuick", "PySide6.QtQuick3D", "PySide6.QtQuickWidgets", "PySide6.QtQml",
    "PySide6.QtMultimedia", "PySide6.QtMultimediaWidgets",
    "PySide6.QtCharts", "PySide6.QtDataVisualization", "PySide6.QtGraphs",
    "PySide6.QtPdf", "PySide6.QtPdfWidgets",
    "PySide6.QtBluetooth", "PySide6.QtNfc", "PySide6.QtPositioning", "PySide6.QtLocation",
    "PySide6.QtSensors", "PySide6.QtSql", "PySide6.QtTest", "PySide6.QtDesigner",
    "PySide6.QtHelp", "PySide6.QtOpenGL", "PySide6.QtOpenGLWidgets",
    "PySide6.QtRemoteObjects", "PySide6.QtScxml", "PySide6.QtSpatialAudio",
    "PySide6.QtTextToSpeech", "PySide6.QtHttpServer",
]

a = Analysis(
    ["main.py"],
    pathex=[],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=excludes,
    noarchive=False,
    cipher=block_cipher,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="PCBDebugger",
    icon="assets/icons/app.ico",
    console=False,          # без чорного вікна консолі; для налагодження -> True
    debug=False,
    strip=False,
    upx=False,              # UPX часто дратує антивіруси
    disable_windowed_traceback=False,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    name="PCBDebugger",
)
