#!/usr/bin/env bash
# Run tests with pytest-html report (report.html in project root)
set -e
cd "$(dirname "$0")"
conda run -n BlueSkyWebTestAutomation pytest tests/ -v --html=report.html --self-contained-html "$@"
echo "Report: file://$(pwd)/report.html"
