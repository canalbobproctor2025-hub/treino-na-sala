@echo off
chcp 65001 >nul
cd /d "%~dp0"
python scripts\copiar_token.py
echo.
pause
