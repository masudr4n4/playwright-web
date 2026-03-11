@echo off
REM Run tests using conda environment BlueSkyWebTestAutomation
cd /d "%~dp0"
call conda run -n BlueSkyWebTestAutomation pytest tests/ -v %*
