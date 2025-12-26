@echo off
echo ========================================
echo    Quick Blur Tool - Uninstaller
echo ========================================
echo.

:: Check if running as administrator
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo This uninstaller needs to be run as Administrator.
    echo Right-click on this file and select "Run as administrator"
    echo.
    pause
    exit /b 1
)

:: Set installation directory
set "INSTALL_DIR=%ProgramFiles%\QuickBlur"
set "DESKTOP=%USERPROFILE%\Desktop"
set "START_MENU=%ProgramData%\Microsoft\Windows\Start Menu\Programs"

echo Uninstalling Quick Blur Tool...
echo.

:: Remove shortcuts
echo Removing shortcuts...
if exist "%DESKTOP%\Quick Blur Tool.lnk" (
    del "%DESKTOP%\Quick Blur Tool.lnk"
    echo Removed desktop shortcut
)

if exist "%START_MENU%\Quick Blur Tool.lnk" (
    del "%START_MENU%\Quick Blur Tool.lnk"
    echo Removed Start Menu shortcut
)

:: Remove installation directory
if exist "%INSTALL_DIR%" (
    echo Removing installation directory...
    rmdir /S /Q "%INSTALL_DIR%"
    echo Removed: %INSTALL_DIR%
)

echo.
echo ========================================
echo Uninstallation Complete!
echo ========================================
echo.
echo Quick Blur Tool has been removed from your system.
echo.
pause
