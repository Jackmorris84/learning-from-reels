@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
  py -3 reels_lernen.py %*
  goto ende
)
where python >nul 2>nul
if %errorlevel%==0 (
  python reels_lernen.py %*
  goto ende
)
echo FEHLER: Python 3.9 oder neuer wurde nicht gefunden.
echo Bitte von python.org installieren und dabei "Add python.exe to PATH" ankreuzen. Danach start.bat nochmal starten.
:ende
echo.
pause
