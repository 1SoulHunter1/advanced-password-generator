# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['../src/app/main.py'],
    pathex=['..'],
    binaries=[],
    datas=[
        # Include user presets if they exist
        ('../src/app/config.py', 'src/app/'),
        ('../src/app/logger.py', 'src/app/'),
        ('../src/app/validators.py', 'src/app/'),
        ('../src/app/generator.py', 'src/app/'),
        ('../src/app/clipboard.py', 'src/app/'),
        ('../src/app/ui.py', 'src/app/'),
        ('../src/app/__init__.py', 'src/app/'),
        ('../src/__init__.py', 'src/'),
    ],
    hiddenimports=[
        'PySide6.QtCore',
        'PySide6.QtGui',
        'PySide6.QtWidgets',
        'pydantic',
        'pyperclip',
    ],
    hookspath=[],
    hooksconfig={},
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
    name='AdvancedPasswordGenerator',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)