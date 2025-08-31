@echo off
REM ========================================================
REM Script de construction Nuitka pour Civisigma Structural
REM Adapté à partir de la configuration PyInstaller originale
REM ========================================================

:: Configuration
set PROJECT_NAME=Civisigma_Structural
set ENTRY_POINT=main.py
set ICON_PATH=assets\icons-2x\app_icon.ico
set OUTPUT_DIR=dist
set VENV_DIR=.venv

:: Initialisation
echo [INFO] Initialisation de l'environnement...
if exist "%OUTPUT_DIR%" rmdir /s /q "%OUTPUT_DIR%"
if exist "build" rmdir /s /q "build"

:: Activation de l'environnement virtuel si existant
if exist "%VENV_DIR%\Scripts\activate.bat" (
    call "%VENV_DIR%\Scripts\activate.bat"
)

:: Détection du chemin Playwright (adapté de votre .spec)
python -c "import os, sys; print(os.path.join('.venv', 'Lib' if sys.platform == 'win32' else 'lib', 'site-packages', 'playwright', 'driver'))" > playwright_path.txt
set /p PLAYWRIGHT_PATH=<playwright_path.txt
del playwright_path.txt

:: Construction de la commande Nuitka
set NUITKA_CMD=python -m nuitka ^
    --standalone ^
    --onefile ^
    --output-dir=%OUTPUT_DIR% ^
    --enable-plugin=pyside6 ^
    --windows-disable-console ^
    --windows-product-version=1.0 ^
    --include-package=artworks.utils ^
    --include-package=artworks.data.constants ^
    --nofollow-import-to=*.ui  ^
    --noinclude-data-files=*.ui

:: Ajout des ressources (adapté de votre section datas)
set NUITKA_CMD=%NUITKA_CMD% ^
    --include-data-dir=artworks\data\csv=artworks\data\csv ^
    --include-data-dir=assets=assets

:: Ajout des drivers Playwright si trouvés
if exist "%PLAYWRIGHT_PATH%" (
    set NUITKA_CMD=%NUITKA_CMD% --include-data-dir=%PLAYWRIGHT_PATH%=playwright\driver
) else (
    echo [WARN] Playwright driver non trouvé dans %PLAYWRIGHT_PATH%
)

:: Ajout de l'icône si existante
if exist "%ICON_PATH%" (
    set NUITKA_CMD=%NUITKA_CMD% --windows-icon-from-ico=%ICON_PATH%
)

:: Exclusion des modules inutiles (adapté de votre .spec)
set NUITKA_CMD=%NUITKA_CMD% ^
    --nofollow-import-to=PyQt5 ^
    --nofollow-import-to=PyQt6

:: Compilation
echo [INFO] Début de la compilation avec Nuitka...
%NUITKA_CMD% %ENTRY_POINT%

:: Vérification du résultat
if exist "%OUTPUT_DIR%\%PROJECT_NAME%.exe" (
    echo [SUCCESS] Build réussi! Exécutable disponible dans %OUTPUT_DIR%\%PROJECT_NAME%.exe
) else (
    echo [ERROR] Échec de la compilation
    exit /b 1
)

pause