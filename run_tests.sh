#!/usr/bin/env bash
# Run tests using conda environment BlueSkyWebTestAutomation
set -e
cd "$(dirname "$0")"
conda run -n BlueSkyWebTestAutomation pytest tests/ -v "$@"
