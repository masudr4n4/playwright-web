@echo off
REM Run tests with pytest-html report (report.html in project root)
cd /d "%~dp0"
call conda run -n BlueSkyWebTestAutomation pytest tests/ -v --html=report.html --self-contained-html %*
echo Report: %CD%\report.html
