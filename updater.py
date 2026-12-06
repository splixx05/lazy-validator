import json
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

from PySide6.QtCore import QThread, Signal
from PySide6.QtWidgets import QApplication, QMessageBox, QProgressDialog

from version import APP_VERSION, ASSET_NAME, GITHUB_REPO


def _parse_version(tag: str) -> tuple[int, ...]:
    """Convert 'v1.2.3' or '1.2.3' into a comparable tuple (1, 2, 3)."""
    clean = tag.strip().lstrip("vV")
    return tuple(int(part) for part in clean.split(".") if part.isdigit())


class UpdateCheckThread(QThread):
    update_available = Signal(str, str)  # (new_version, download_url)

    def run(self):
        # Skip update checks when running directly from source during development
        if not getattr(sys, "frozen", False):
            return

        api_url = f"https://api.github.com/repos/{GITHUB_REPO}/releases/latest"
        req = urllib.request.Request(
            api_url,
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "LazyValidator-Updater",
            },
        )

        try:
            with urllib.request.urlopen(req, timeout=5) as response:
                data = json.loads(response.read().decode("utf-8"))

            latest_tag = data.get("tag_name", "")
            if not latest_tag or _parse_version(latest_tag) <= _parse_version(
                APP_VERSION
            ):
                return

            for asset in data.get("assets", []):
                if asset.get("name") == ASSET_NAME:
                    self.update_available.emit(
                        latest_tag.lstrip("vV"),
                        asset["browser_download_url"],
                    )
                    return
        except Exception:
            # Fail silently if offline, rate-limited, or repo has no releases yet
            pass


class UpdateDownloadThread(QThread):
    finished_install = Signal(str)  # path to extracted .app
    failed = Signal(str)

    def __init__(self, download_url: str):
        super().__init__()
        self.download_url = download_url

    def run(self):
        try:
            tmp_dir = Path(tempfile.mkdtemp(prefix="lazyvalidator_update_"))
            zip_path = tmp_dir / ASSET_NAME
            extract_dir = tmp_dir / "extracted"
            extract_dir.mkdir()

            req = urllib.request.Request(
                self.download_url,
                headers={"User-Agent": "LazyValidator-Updater"},
            )
            with (
                urllib.request.urlopen(req, timeout=60) as resp,
                open(zip_path, "wb") as out,
            ):
                shutil.copyfileobj(resp, out)

            # Use macOS 'ditto' instead of Python's zipfile to preserve symlinks & +x permissions
            subprocess.run(
                ["ditto", "-xk", str(zip_path), str(extract_dir)],
                check=True,
            )

            new_app = extract_dir / "Lazy Validator.app"
            if not new_app.exists():
                raise FileNotFoundError(
                    "Lazy Validator.app not found inside release archive."
                )

            self.finished_install.emit(str(new_app))
        except Exception as exc:
            self.failed.emit(str(exc))


def _get_current_app_bundle() -> Path:
    """Resolve the running /Applications/Lazy Validator.app path from sys.executable."""
    exe_path = Path(sys.executable).resolve()
    # Inside bundle: .../Lazy Validator.app/Contents/MacOS/Lazy Validator
    for parent in exe_path.parents:
        if parent.suffix == ".app":
            return parent
    return Path("/Applications/Lazy Validator.app")


def check_for_updates(parent_window) -> UpdateCheckThread:
    """Start non-blocking update check and handle prompt/install on the UI thread."""
    checker = UpdateCheckThread(parent_window)

    def on_update_found(new_version: str, download_url: str):
        reply = QMessageBox.question(
            parent_window,
            "Update Available",
            f"Lazy Validator {new_version} is available (you have {APP_VERSION}).\n\n"
            "Do you want to download and install it now?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if reply != QMessageBox.StandardButton.Yes:
            return

        progress = QProgressDialog("Downloading update...", None, 0, 0, parent_window)
        progress.setWindowTitle("Updating Lazy Validator")
        progress.setCancelButton(None)
        progress.show()

        downloader = UpdateDownloadThread(download_url)
        parent_window._update_downloader = downloader  # keep reference alive

        def on_ready(new_app_path: str):
            progress.close()
            target_app = _get_current_app_bundle()
            pid = os.getpid()

            # Wait until this process exits, replace .app, strip quarantine, and relaunch
            swap_script = (
                f"while kill -0 {pid} 2>/dev/null; do sleep 0.2; done; "
                f'rm -rf "{target_app}"; '
                f'cp -R "{new_app_path}" "{target_app}"; '
                f'xattr -cr "{target_app}"; '
                f'open "{target_app}"'
            )
            subprocess.Popen(
                ["/bin/sh", "-c", swap_script],
                start_new_session=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            QApplication.quit()

        def on_error(err_msg: str):
            progress.close()
            QMessageBox.warning(
                parent_window,
                "Update Failed",
                f"Could not install update:\n{err_msg}",
            )

        downloader.finished_install.connect(on_ready)
        downloader.failed.connect(on_error)
        downloader.start()

    checker.update_available.connect(on_update_found)
    checker.start()
    return checker
