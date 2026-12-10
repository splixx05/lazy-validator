#!/usr/bin/env bash

set -euo pipefail

APP_NAME="Lazy Validator"
TARGET_DIR="/Applications"
APP_PATH="${TARGET_DIR}/${APP_NAME}.app"

echo "🛑 Stopping '${APP_NAME}' if running..."
osascript -e "quit app \"${APP_NAME}\"" 2>/dev/null || true
sleep 1

echo "🗑️ Removing '${APP_NAME}' from ${TARGET_DIR}..."
if [ -d "${APP_PATH}" ]; then
  rm -rf "${APP_PATH}"
  echo "   ✔ Removed ${APP_PATH}"
else
  echo "   ℹ️ App was not installed in ${TARGET_DIR}"
fi

echo "🧹 Cleaning local build artifacts..."
rm -rf build dist

echo "✅ Done! '${APP_NAME}' has been completely uninstalled."
