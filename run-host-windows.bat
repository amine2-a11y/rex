@echo off
cd /d "%~dp0"
python host.py
if errorlevel 1 (
  echo.
  echo If port 443 permission is denied, open CMD and run:
  echo set AMINE_PORT=8443
  echo python host.py
  pause
)
