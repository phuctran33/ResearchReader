@echo off
rem ResearchReader source launcher for Windows.
setlocal
cd /d "%~dp0"
set PYTHONUTF8=1
if exist ".venv\Scripts\researchreader.exe" goto run

echo Setting up ResearchReader...
if not exist ".venv\Scripts\python.exe" (
  py -3.11 -m venv .venv || goto nopython
)
".venv\Scripts\python.exe" -m pip install --upgrade pip || goto fail
".venv\Scripts\python.exe" -m pip install -r requirements-windows.lock || goto fail
".venv\Scripts\python.exe" -m pip install --no-deps --no-build-isolation -e . || goto fail

:run
start "ResearchReader" ".venv\Scripts\pythonw.exe" -m easyread serve --open --exit-on-close
exit /b 0

:nopython
echo.
echo Install CPython 3.11 x64 from https://www.python.org/downloads/ with the Python launcher.
echo (tick "Add python.exe to PATH" during install), then double-click start.cmd again.
pause
exit /b 1

:fail
echo.
echo Setup failed. See the messages above.
pause
exit /b 1
