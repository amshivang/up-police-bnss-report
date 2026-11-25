@echo off
title UP Police BNSS 126/135 Report Generator
echo ======================================================================
echo    Uttar Pradesh Police - BNSS 126/135 Report Generation System
echo                 dhara 126/135 BNSS - Chalani Report
echo ======================================================================
echo.
where py >nul 2>nul
if %errorlevel%==0 (
  echo Launching local PWA server on http://127.0.0.1:8080 ...
  py -3 "%~dp0server.py"
  goto :eof
)
where python >nul 2>nul
if %errorlevel%==0 (
  echo Launching local PWA server on http://127.0.0.1:8080 ...
  python "%~dp0server.py"
  goto :eof
)
echo Python not found. Opening index.html directly in your default browser...
start "" "%~dp0index.html"
echo.
pause
