@echo off
setlocal DisableDelayedExpansion
pushd "%~dp0"
py -3 -B -c "import sys; sys.exit(sys.version_info < (3, 12))" >nul 2>&1
if not errorlevel 1 (
    py -3 -B app.py
) else (
    python -B -c "import sys; sys.exit(sys.version_info < (3, 12))" >nul 2>&1
    if errorlevel 1 (
        echo Install Python 3.12 or newer from https://www.python.org/downloads/
        pause
        popd
        exit /b 1
    )
    python -B app.py
)
set "RESULT=%errorlevel%"
if not "%RESULT%"=="0" pause
popd
exit /b %RESULT%
