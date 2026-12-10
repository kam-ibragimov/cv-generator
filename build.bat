@echo off
rem Builds every CV from my_cv\*.yaml into my_cv\output\<file name>\ (PDF and Markdown).
rem The first run creates .venv and installs the packages from requirements.txt.
setlocal
chcp 65001 >nul
cd /d "%~dp0"
set PYTHONUTF8=1
set "PYTHONPATH=%CD%\src"
set "VENV_PYTHON=.venv\Scripts\python.exe"
set "INSTALLED=.venv\installed-requirements.txt"
set FOUND=
set FAILED=

if exist "%VENV_PYTHON%" goto install

set PYTHON=
for %%P in ("py -3" "python") do if not defined PYTHON (
    %%~P -c "import sys; sys.exit(sys.version_info < (3, 12))" >nul 2>nul && set "PYTHON=%%~P"
)
if not defined PYTHON (
    echo Python 3.12 or newer is not installed. See https://www.python.org/downloads/
    set FAILED=1
    goto end
)
echo Creating the virtual environment...
%PYTHON% -m venv .venv
if errorlevel 1 (
    echo Could not create the virtual environment.
    set FAILED=1
    goto end
)

:install
rem Install only on the first run or after requirements.txt has changed:
fc /b requirements.txt "%INSTALLED%" >nul 2>nul
if not errorlevel 1 goto build
echo Installing packages. This may take a minute...
"%VENV_PYTHON%" -m pip install --quiet --disable-pip-version-check -r requirements.txt
if errorlevel 1 (
    echo Could not install the packages. See the errors above.
    set FAILED=1
    goto end
)
copy /y requirements.txt "%INSTALLED%" >nul

:build
for %%F in (my_cv\*.yaml my_cv\*.yml) do (
    set FOUND=1
    echo.
    echo === %%~nxF
    "%VENV_PYTHON%" -m rendercv render "%%F" --output-folder "%CD%\my_cv\output\%%~nF" --dont-generate-png --dont-generate-html
    if errorlevel 1 set FAILED=1
)

if not defined FOUND (
    echo No YAML files in the my_cv folder. Copy one from the examples folder and edit it.
    set FAILED=1
    goto end
)

echo.
if defined FAILED (
    echo Some CVs were not built. See the errors above.
) else (
    echo Done. The results are in my_cv\output
)

:end
echo.
pause
if defined FAILED exit /b 1
exit /b 0
