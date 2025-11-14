# Advanced Password Generator

A production-ready Python application for generating secure passwords with a modern GUI interface.

## Overview

This application provides a secure password generator that uses cryptographically strong randomness via Python's `secrets` module. It features a PySide6-based graphical user interface for easy interaction, clipboard integration, and comprehensive validation.

## Features

- **Secure Generation**: Uses `secrets` module for cryptographically secure random passwords
- **GUI Interface**: Built with PySide6 for cross-platform compatibility
- **Clipboard Integration**: Automatic copying to clipboard using pyperclip
- **Validation**: Input validation using Pydantic models
- **Logging**: Comprehensive logging for debugging and monitoring
- **Error Handling**: Robust error handling throughout the application
- **Modular Design**: Clean, maintainable code structure
- **Testing**: Full test coverage with pytest

## Requirements

- Python 3.8 or higher
- PySide6
- pyperclip
- pydantic
- pytest (for testing)

## Installation

1. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```

2. Activate the virtual environment:
   - **Windows PowerShell**: `.\.venv\Scripts\Activate.ps1`
   - **Windows CMD**: `.\.venv\Scripts\activate.bat`
   - **Linux/Mac**: `source .venv/bin/activate`

3. Upgrade pip:
   ```bash
   pip install --upgrade pip
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

```bash
python -m src.app.main
```

## Testing

```bash
pytest
```

## Project Structure

```
advanced_password_generator/
├── README.md
├── .gitignore
├── requirements.txt
├── src/
│   └── app/
│       ├── __init__.py
│       └── main.py
└── tests/
    └── ...
```

## Security Notes

⚠️ **Important Security Considerations:**

- **Clipboard Security**: Passwords copied to clipboard are accessible to other applications. Use the auto-clear feature (enabled by default) to automatically clear the clipboard after 10 seconds.
- **No Password Logging**: Generated passwords are never logged or stored.
- **Secure Generation**: Uses Python's `secrets` module for cryptographically secure randomness.
- **Dependency Security**: All dependencies are pinned to specific versions.

For detailed security information, see [SECURITY.md](SECURITY.md).

## Packaging

The application can be packaged as a standalone Windows executable using PyInstaller:

```bash
pip install pyinstaller
pyinstaller packaging/build.spec
```

This creates `dist/AdvancedPasswordGenerator.exe` that runs without requiring Python installation.

See [docs/packaging.md](docs/packaging.md) for detailed packaging instructions.