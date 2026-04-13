# -*- mode: python ; coding: utf-8 -*-
# AxonCam.spec - PyInstaller build spec

import sys
import os

block_cipher = None

a = Analysis(
    ['axoncam.py'],
    pathex=['.'],
    binaries=[],
    datas=[],
    hiddenimports=[
        'PIL', 'PIL._imaging', 'PIL.Image', 'PIL.ImageDraw', 'PIL.ImageFont',
        'cv2', 'numpy', 'mss', 'mss.windows', 'mss.darwin', 'mss.linux',
        'pynput', 'pynput.keyboard', 'pynput.mouse',
        'pynput.keyboard._win32', 'pynput.mouse._win32',
        'pystray', 'pystray._win32',
        'tkinter', 'tkinter.ttk', 'tkinter.filedialog', 'tkinter.messagebox',
        'config_manager', 'recorder', 'keybind_manager',
        'onboarding', 'settings_window', 'main_window',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['matplotlib', 'scipy', 'pandas', 'IPython', 'notebook'],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='AxonCam',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,          # No console window
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,              # Add icon.ico here if you have one
    version=None,
)
