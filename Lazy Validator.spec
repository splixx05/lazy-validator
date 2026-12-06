# -*- mode: python ; coding: utf-8 -*-

import os
import sys

sys.path.insert(0, os.path.abspath('.'))
from version import APP_VERSION

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('assets', 'assets'),
        ('schemas', 'schemas'),
    ],
    hiddenimports=[
        'lxml._elementpath',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        # Keep the bundle lean by excluding unused heavy toolkits
        'tkinter',
        'unittest',
        'pydoc',
        'PySide6.QtWebEngineCore',
        'PySide6.QtWebEngineWidgets',
        'PySide6.Qt3DCore',
        'PySide6.Qt3DRender',
        'PySide6.QtMultimedia',
        'PySide6.QtQml',
        'PySide6.QtQuick',
    ],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='Lazy Validator',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    name='Lazy Validator',
)

app = BUNDLE(
    coll,
    name='Lazy Validator.app',
    icon='assets/icon.icns',
    bundle_identifier='ch.local.lazyvalidator',
    info_plist={
        'CFBundleName': 'Lazy Validator',
        'CFBundleDisplayName': 'Lazy Validator',
        'CFBundleShortVersionString': APP_VERSION,
        'CFBundleVersion': APP_VERSION,
        'NSHighResolutionCapable': True,
        'LSMinimumSystemVersion': '12.0',
        # Optional: allow dragging .xml files onto the Dock icon later
        'CFBundleDocumentTypes': [
            {
                'CFBundleTypeName': 'XML Document',
                'CFBundleTypeRole': 'Viewer',
                'LSItemContentTypes': ['public.xml'],
            }
        ],
    },
)
