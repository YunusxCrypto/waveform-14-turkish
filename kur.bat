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

echo Turkce dil paketi kuruluyor...
python "%~dp0patch_waveform14.py"
if %errorlevel% neq 0 (
    echo.
    echo [HATA] Kurulum tamamlanamadi. Python 3 yuklu oldugundan emin olun.
    pause
    exit /b 1
)

echo.
echo [BASARILI] Waveform 14 Turkce olarak baslatiliyor...
if exist "C:\Program Files\Tracktion\Waveform 14\Waveform 14.exe" (
    explorer.exe "C:\Program Files\Tracktion\Waveform 14\Waveform 14.exe"
)
echo Kurulum tamamlandi. Bu pencereyi kapatabilirsiniz.
pause
