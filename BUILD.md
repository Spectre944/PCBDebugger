# Сборка PCB Debugger в exe

## Быстро

```bat
build.bat
```

Скрипт сам создаёт `venv`, ставит зависимости из `requirements.txt` + `requirements-build.txt`
и запускает PyInstaller по `pcbdebugger.spec`. Результат:

```
dist/PCBDebugger/
├── PCBDebugger.exe
├── _internal/          ← Python, Qt, assets, дефолтные конфиги
└── config/             ← появляется при первом запуске (редактируемые настройки)
```

На другой ПК копируется **вся папка** `dist/PCBDebugger` (или zip с ней). Python там не нужен,
KiCad — нужен (программа его запускает и подключается к нему по IPC API).

## Вручную

```bat
py -3 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt -r requirements-build.txt
pyinstaller pcbdebugger.spec --noconfirm --clean
```

## Что важно знать

* **Пути.** Все файлы берутся через `backend/paths.py`, а не относительно текущей папки:
  * `resource_path(...)` — шрифты, иконки, стили, перевод (в exe лежат в `_internal/assets`);
  * `config_path(...)` — `config/*.json` рядом с exe. Если файла нет, копируется дефолтный
    из сборки, так что `settings.json`/`scenario.json` можно править без пересборки.
  Новые файлы-ресурсы нужно добавить в `datas` в `pcbdebugger.spec`.
* **onedir, а не onefile.** Один exe (`--onefile`) возможен, но он при каждом запуске
  распаковывает ~100 МБ во `%TEMP%`, стартует в разы медленнее и чаще ловит ложные
  срабатывания антивирусов. Для установки на рабочие места лучше папка + ярлык
  или инсталлятор (ниже).
* **Консоль.** В spec стоит `console=False`. Если exe молча не стартует — поставьте
  `console=True`, пересоберите и посмотрите traceback.
* **Размер.** Неиспользуемые модули Qt (WebEngine, QML, 3D, Multimedia…) исключены в spec.
  Если когда-нибудь понадобится, например, `QtCharts` — уберите его из `excludes`.

## Автосборка на GitHub

`.github/workflows/build-windows.yml` собирает exe на `windows-latest`:

* вручную: **Actions → Build Windows exe → Run workflow** — zip появится в Artifacts;
* при пуше тега: `git tag v1.0.0 && git push --tags` — zip ещё и прикрепится к GitHub Release.

## Следующие шаги (по желанию)

* **Инсталлятор** — [Inno Setup](https://jrsoftware.org/isinfo.php): ярлык в «Пуске»,
  удаление через «Программы и компоненты». На вход — папка `dist/PCBDebugger`.
  Если ставить в `Program Files`, настройки лучше перенести в `%APPDATA%\PCBDebugger`
  (поменять `CONFIG_DIR` в `backend/paths.py`), потому что туда нет прав на запись.
* **Версия в свойствах exe** — `pyinstaller-versionfile` + параметр `version=` в `EXE(...)`.
* **Nuitka** вместо PyInstaller — компилирует в C, exe быстрее стартует и реже
  смущает антивирусы, но сборка дольше: `nuitka --standalone --enable-plugin=pyside6
  --windows-console-mode=disable --include-data-dir=assets=assets main.py`.
