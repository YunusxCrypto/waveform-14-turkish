@echo off
chcp 65001 >nul
net session >nul 2>&1
if %errorlevel% neq 0 (
    echo Yonetici izni isteniyor...
    powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
    exit /b
)

echo Waveform 14 kapatiliyor...
taskkill /F /IM "Waveform 14.exe" >nul 2>&1
timeout /t 2 /nobreak >nul

echo Orijinal Waveform 14 geri yukleniyor...
python "%~dp0patch_waveform14.py" --restore
if %errorlevel% neq 0 (
    echo.
    echo [HATA] Geri yukleme tamamlanamadi.
    pause
    exit /b 1
)

echo.
echo [BASARILI] Orijinal ingilizce surum geri yuklendi!
pause
