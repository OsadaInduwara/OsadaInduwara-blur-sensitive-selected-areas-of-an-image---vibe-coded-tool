@echo off
echo ========================================
echo    Quick Blur Tool - Installer
echo ========================================
echo.

:: Check if running as administrator
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo This installer needs to be run as Administrator.
    echo Right-click on this file and select "Run as administrator"
    echo.
    pause
    exit /b 1
)

:: Set installation directory
set "INSTALL_DIR=%ProgramFiles%\QuickBlur"
set "DESKTOP=%USERPROFILE%\Desktop"
set "START_MENU=%ProgramData%\Microsoft\Windows\Start Menu\Programs"

echo Installing Quick Blur Tool...
echo.

:: Create installation directory
if not exist "%INSTALL_DIR%" (
    mkdir "%INSTALL_DIR%"
    echo Created installation directory: %INSTALL_DIR%
)

:: Copy executable
echo Copying application files...
copy /Y "dist\QuickBlur.exe" "%INSTALL_DIR%\QuickBlur.exe" >nul
if %errorLevel% neq 0 (
    echo ERROR: Failed to copy files!
    pause
    exit /b 1
)

:: Create desktop shortcut
echo Creating desktop shortcut...
powershell -Command "$WshShell = New-Object -ComObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%DESKTOP%\Quick Blur Tool.lnk'); $Shortcut.TargetPath = '%INSTALL_DIR%\QuickBlur.exe'; $Shortcut.WorkingDirectory = '%INSTALL_DIR%'; $Shortcut.Description = 'Quick Blur Tool - Blur sensitive information in images'; $Shortcut.Save()"

:: Create Start Menu shortcut
echo Creating Start Menu shortcut...
powershell -Command "$WshShell = New-Object -ComObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%START_MENU%\Quick Blur Tool.lnk'); $Shortcut.TargetPath = '%INSTALL_DIR%\QuickBlur.exe'; $Shortcut.WorkingDirectory = '%INSTALL_DIR%'; $Shortcut.Description = 'Quick Blur Tool - Blur sensitive information in images'; $Shortcut.Save()"

echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo Quick Blur Tool has been installed to:
echo %INSTALL_DIR%
echo.
echo Shortcuts created:
echo - Desktop: Quick Blur Tool
echo - Start Menu: Quick Blur Tool
echo.
echo You can now launch the application from your desktop or Start Menu.
echo.
pause
