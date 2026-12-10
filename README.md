# Lazy Validator

A lightweight macOS desktop application built with **PySide6** and **lxml** for fast offline validation of ISO 20022 XML files (`camt.053` and `pain.001`) against official XSD schemas.

## Features

- **Drag & Drop Queue:** Drop multiple `.xml` files directly into the window or select them via file dialog.
- **Supported ISO 20022 Schemas:**
  - `camt.053 V04` (`camt053V4.xsd`)
  - `camt.053 V08` (`camt053V8.xsd`)
  - `pain.001 V09` (`pain001V9.xsd`)
- **Detailed Error Reporting:** Displays exact line numbers, column positions, and schema violation messages for invalid files.
- **Auto-Updater:** Checks GitHub Releases on launch and updates `/Applications/Lazy Validator.app` automatically when a new version is published.

---

## Project Structure

```text
LazyValidator/
├── .github/
│   └── workflows/
│       └── release.yml      # Automated macOS build & GitHub Release pipeline
├── assets/
│   ├── icon.icns            # macOS application icon
│   └── logo.png             # In-app header logo
├── schemas/
│   ├── camt053V4.xsd
│   ├── camt053V8.xsd
│   └── pain001V9.xsd
├── build.sh                 # Local PyInstaller build & install script
├── deinstall.sh             # Local uninstall & build cleanup script
├── Lazy Validator.spec      # PyInstaller macOS .app bundle configuration
├── main.py                  # PySide6 GUI & application entry point
├── requirements.txt         # Python dependencies
├── theme.py                 # Qt Fusion stylesheet
├── updater.py               # GitHub Releases background updater
├── validator.py             # Compiled lxml XSD validation logic
└── version.py               # Single source of truth for app version
```

---

## Local Development

1. Create and activate a virtual environment:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run from source:

```bash
python main.py
```

> Note:
> The auto-updater is automatically skipped when running unbundled from source.

---

## Building & Uninstalling Locally (macOS)

To build `Lazy Validator.app` locally and install it into `/Applications`:

```bash
chmod +x build.sh
./build.sh
```

To uninstall `Lazy Validator.app` from `/Applications` and remove local build artifacts (`build/` and `dist/`):

```bash
chmod +x deinstall.sh
./deinstall.sh
```

---

## Releasing a New Version (GitHub Actions)

Releases are built automatically on macOS runners whenever a version tag (`v*`) is pushed:

1. Update `APP_VERSION` in `version.py` (e.g. `"1.0.1"`).
2. Commit and push the matching Git tag:

```bash
git add .
git commit -m "Release v1.0.1"
git tag v1.0.1
git push && git push --tags
```

3. Once the GitHub Actions workflow completes, open Lazy Validator on your Mac to automatically download and install the update.

---

## Contributing & Feedback

Found a bug or have an idea for an improvement? Feel free to open an issue or submit a pull request—I'm happy to help debug or review PRs.

## License

This project is provided under the MIT License. The software is provided "as is", without warranty of any kind, express or implied. See the LICENSE file for details.
