#!/usr/bin/env bash
set -euo pipefail

APP_NAME="Lazy Validator"
SPEC_FILE="${APP_NAME}.spec"
DIST_APP="dist/${APP_NAME}.app"
TARGET_DIR="/Applications"

echo "🧹 Clean old builds..."
rm -rf build dist

echo "🔨 Start PyInstaller build..."
.venv/bin/python -m PyInstaller --clean --noconfirm "${SPEC_FILE}"

echo "🔍 Check bundled schemas..."
if [ ! -d "${DIST_APP}/Contents/Resources/schemas" ]; then
  echo "❌ ERROR: Folder with schemas is missing!"
  exit 1
fi
ls -1 "${DIST_APP}/Contents/Resources/schemas"

echo "📦 Installing to ${TARGET_DIR} and removing quarantine..."
rm -rf "${TARGET_DIR}/${APP_NAME}.app"
cp -R "${DIST_APP}" "${TARGET_DIR}/"
xattr -cr "${TARGET_DIR}/${APP_NAME}.app"

echo "✅ Done! '${APP_NAME}' is installed under ${TARGET_DIR}/${APP_NAME}.app and ready to use!"
