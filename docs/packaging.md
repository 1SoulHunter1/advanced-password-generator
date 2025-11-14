# Packaging Guide for Advanced Password Generator

This document provides instructions for building and packaging the Advanced Password Generator application for Windows distribution.

## Prerequisites

- Python 3.11+ installed
- Virtual environment activated
- All dependencies installed (`pip install -r requirements.txt`)
- PyInstaller installed (`pip install pyinstaller`)

## Building the Executable

### Step 1: Install PyInstaller
```bash
pip install pyinstaller
```

### Step 2: Run PyInstaller with the spec file
```bash
pyinstaller packaging/build.spec
```

This will create:
- `dist/AdvancedPasswordGenerator.exe` - The standalone executable
- `build/` - Temporary build files (can be deleted after successful build)

### Step 3: Test the executable
1. Copy `AdvancedPasswordGenerator.exe` to a clean test environment
2. Run the executable
3. Verify all functionality works:
   - UI loads correctly
   - Password generation works
   - Clipboard operations work
   - Presets load/save
   - No missing dependencies errors

## Advanced Configuration

### Adding an Icon
To add a custom icon to the executable:

1. Create or obtain an `.ico` file (256x256 recommended)
2. Update `packaging/build.spec`:
   ```python
   exe = EXE(
       # ... existing parameters ...
       icon='path/to/icon.ico',
       # ... rest of parameters ...
   )
   ```

### Including Additional Data Files
If you need to include additional files (icons, default presets, etc.), add them to the `datas` list in `build.spec`:

```python
datas=[
    ('src/assets/icon.png', 'assets/'),
    ('docs/README.md', 'docs/'),
    # ... other files ...
],
```

### Code Signing (Optional)
For production distribution, sign the executable:

1. Obtain a code signing certificate
2. Use signtool.exe (Windows SDK) or similar:
   ```bash
   signtool sign /f certificate.pfx /p password /d "Advanced Password Generator" dist/AdvancedPasswordGenerator.exe
   ```

Or configure in the spec file:
```python
exe = EXE(
    # ... existing parameters ...
    codesign_identity='certificate_subject_name',
    # ... rest of parameters ...
)
```

## Distribution

### Single File Distribution
The current configuration creates a single executable file that can be distributed as-is. Users just need to double-click to run.

### Folder Distribution (Alternative)
To create a folder distribution instead of a single file, modify `build.spec`:

```python
exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='AdvancedPasswordGenerator',
    debug=False,
    # ... other options ...
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='AdvancedPasswordGenerator'
)
```

This creates a folder with the executable and supporting files.

## Troubleshooting

### Common Issues

1. **Missing modules**: Add to `hiddenimports` in `build.spec`
2. **Qt plugins not found**: Ensure PySide6 is properly installed
3. **Large file size**: Use UPX compression (enabled by default)
4. **Antivirus false positives**: Common with PyInstaller executables; code signing helps

### Testing on Clean Environment
Always test the built executable on a clean Windows VM without Python installed to ensure all dependencies are bundled correctly.

### Performance Considerations
- Single-file executables start slower but are easier to distribute
- Folder distributions start faster but require keeping all files together
- UPX compression reduces file size but may trigger antivirus warnings

## Version Information
- PyInstaller version: Latest compatible with Python 3.11+
- Target OS: Windows 10/11
- Architecture: 64-bit (default)

For more information, see the [PyInstaller documentation](https://pyinstaller.readthedocs.io/).