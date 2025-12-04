# -*- mode: python ; coding: utf-8 -*-
# PyInstaller配置文件 - 流马工作小助手

import os

block_cipher = None

a = Analysis(
    ['src/main.py'],
    pathex=[],
    binaries=[],
    datas=[
        # 包含整个assets目录及其所有子目录
        ('src/assets', 'assets'),
    ],
    hiddenimports=[
        'PySide6.QtCore',
        'PySide6.QtGui',
        'PySide6.QtWidgets',
        'PySide6.QtWebEngineWidgets',
        'PySide6.QtWebEngineCore',
        'assistant_features',
        'command_executor',
        'work_assistant_features',
        'work_tools',
        'work_tools_dialogs',
        'work_assistant_tools',
        'local_ai',
        'model_selector',
        'visual_effects',
        'game_dialogs',
        'game_systems',
        'shop_items_new',
    ],
    hookspath=[],
    runtime_hooks=[],
    excludes=[],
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
    name='流马工作小助手',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    icon='app_icon.ico' if os.path.exists('app_icon.ico') else None,
)

