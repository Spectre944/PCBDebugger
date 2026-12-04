@echo off
rem ------------------------------------------------------------------
rem  Збірка PCB Debugger у dist\PCBDebugger\PCBDebugger.exe
rem  Запуск: подвійний клік або "build.bat" з кореня проєкту.
rem ------------------------------------------------------------------
setlocal
cd /d "%~dp0"

if not exist venv (
    echo [1/3] Створення venv...
    py -3 -m venv venv || goto :error
)

echo [2/3] Встановлення залежностей...
call venv\Scripts\activate.bat || goto :error
python -m pip install --upgrade pip >nul
pip install -r requirements.txt -r requirements-build.txt || goto :error

echo [3/3] PyInstaller...
pyinstaller pcbdebugger.spec --noconfirm --clean || goto :error

echo.
echo Готово: dist\PCBDebugger\PCBDebugger.exe
echo Для передачі на інший ПК копіюйте всю теку dist\PCBDebugger
exit /b 0

:error
echo.
echo ПОМИЛКА збірки (код %errorlevel%)
exit /b 1
