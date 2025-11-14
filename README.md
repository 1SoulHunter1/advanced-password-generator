<div align="center">

# Advanced Password Generator

[![CI](https://github.com/1SoulHunter1/advanced-password-generator/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/1SoulHunter1/advanced-password-generator/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)
![GUI](https://img.shields.io/badge/GUI-PySide6-41b883.svg)
![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)

A production‑ready, secure password generator with a modern PySide6 GUI, strong validation, and thoughtful security defaults.

</div>

## Why This Stands Out

- **Security first**: Cryptographically secure randomness via `secrets`, no password logging, optional clipboard auto‑clear.
- **Great UX**: Clean Qt UI, keyboard shortcuts (Ctrl+G generate, Ctrl+C copy), presets, and user‑saved profiles.
- **Practical power**: Exclude ambiguous characters, enforce character‑class rules, and tailor charsets precisely.
- **Reliable**: Extensive tests with `pytest`, pinned dependencies, and CI on every push/PR.
- **Ready to ship**: One‑command packaging with PyInstaller for a native Windows executable.

## Quick Start (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -U pip
pip install -r requirements.txt
python -m src.app.main
```

> Tip: Tests run with `pytest -q` (no extra PYTHONPATH tweaks needed; configured via `pytest.ini`).

## Features

- **Secure generation**: Uses Python’s `secrets` for cryptographically strong randomness.
- **Smart validation**: Pydantic‑powered input validation and business rules.
- **Presets**: Built‑ins like `high_entropy`, `memorable`, `pin`, `passphrase` plus user‑saved presets.
- **Rule enforcement**: Optionally ensures at least one char from each selected class.
- **Clipboard safety**: Copy with optional auto‑clear after 10 seconds.
- **Ambiguity control**: One‑click exclusion of `0 O 1 l I`.
- **Keyboard shortcuts**: Ctrl+G (generate), Ctrl+C (copy).
- **Logs that help**: Structured logging for key actions and errors.

## Usage Guide

1. Launch the app: `python -m src.app.main`.
2. Pick a preset or configure options:
   - Length (8–128)
   - Include: lowercase, uppercase, digits, symbols
   - Exclude characters (plus optional “Exclude ambiguous”)
3. Click “Generate Password” (or press Ctrl+G).
4. Click “Copy to Clipboard” (or Ctrl+C). Enable auto‑clear for extra safety.
5. Save your current settings as a custom preset; they persist at:
   - Windows/macOS/Linux: `~/.config/advanced_password_generator/user_presets.json`

## Configuration & Presets

Defined in `src/app/config.py`:

- **Defaults**: length `12`, symbols `!@#$%^&*()_+-=[]{}|;:,.<>?`, min `8`, max `128`.
- **Character sets**: `UPPERCASE`, `LOWERCASE`, `DIGITS`, `DEFAULT_SYMBOLS`.
- **Ambiguous set**: `0O1lI` (quick exclude from the UI).
- **Built‑in presets**:
  - `high_entropy`: 32 chars, all classes
  - `memorable`: 16 chars, letters + digits
  - `pin`: 6 digits
  - `passphrase`: 20 chars, letters only

## Development

```powershell
# Run tests
pytest -q

# Run the app
python -m src.app.main
```

Project layout:

```
advanced_password_generator/
├─ src/
│  └─ app/
│     ├─ main.py         # Entry point
│     ├─ ui.py           # PySide6 UI
│     ├─ generator.py    # Secure generation logic
│     ├─ validators.py   # Pydantic models & rules
│     ├─ clipboard.py    # Clipboard helpers (auto‑clear)
│     ├─ config.py       # Constants & presets
│     └─ logger.py       # Logging factory
├─ src/tests/            # Pytest suite (33 tests)
├─ .github/workflows/ci.yml
├─ requirements.txt
├─ SECURITY.md
└─ docs/
   ├─ packaging.md
   └─ audit_fixes.md
```

## Packaging (Windows)

Build a standalone executable with PyInstaller (spec provided):

```powershell
pip install pyinstaller
pyinstaller packaging/build.spec
```

Output appears under `dist/` (e.g., `AdvancedPasswordGenerator.exe`). See `docs/packaging.md` for signing and distribution tips.

## Security Notes

- **No secrets logged**: Generated passwords are never persisted or logged.
- **Clipboard risk**: Other apps can read clipboard; consider auto‑clear.
- **Strong RNG**: Uses `secrets.SystemRandom` under the hood.
- **Pinned deps**: Reproducible installs via `requirements.txt`.

Read more in [SECURITY.md](SECURITY.md).

## Continuous Integration

- GitHub Actions runs tests on every push and pull request.
- Badge reflects the status of the `main` branch.

## Troubleshooting

- "PySide6 not available": Ensure `pip install -r requirements.txt` completed successfully.
- Linux clipboard: `pyperclip` may need `xclip` or `xsel` installed (`sudo apt install xclip`).
- App doesn’t start on Wayland/X11: Ensure Qt platform plugins are present (distro packages usually include them).

## Contributing

Issues and PRs are welcome! If proposing a feature, please include a brief rationale and, if possible, tests.

---

Built with ❤️ for secure, convenient password generation.