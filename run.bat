@echo off
set "PROJECT_DIR=%~dp0"
"%PROJECT_DIR%venv\Scripts\python.exe" "%PROJECT_DIR%main.py"
if errorlevel 1 exit /b %errorlevel%
