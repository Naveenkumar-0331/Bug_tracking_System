#!/bin/bash
# =============================================================================
# Bug Tracking & Change Management System — Deployment Script
# =============================================================================
# This script sets up a Python virtual environment, installs dependencies,
# and starts the Flask application.
#
# Usage:  bash deploy/run.sh
# =============================================================================

set -e

echo "============================================================"
echo "  Bug Tracking & Change Management System — Deploy Script"
echo "============================================================"

# Navigate to project root (parent of deploy/)
cd "$(dirname "$0")/.."

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "[1/3] Creating virtual environment..."
    python3 -m venv .venv
else
    echo "[1/3] Virtual environment already exists."
fi

# Activate virtual environment and install dependencies
echo "[2/3] Installing dependencies..."
source .venv/bin/activate
pip install -r requirements.txt --quiet

# Start the application
echo "[3/3] Starting the application..."
echo ""
python src/app.py