"""
PySide6 UI components for the Advanced Password Generator.

This module defines the main window and user interface elements
for the password generator application.
"""

import json
from pathlib import Path

from PySide6.QtCore import QTimer  # type: ignore
from PySide6.QtGui import QKeySequence, QShortcut  # type: ignore
from PySide6.QtWidgets import (  # type: ignore
    QCheckBox,
    QComboBox,
    QGroupBox,
    QHBoxLayout,
    QInputDialog,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from .clipboard import copy_to_clipboard, copy_with_timeout
from .config import AMBIGUOUS, PRESETS
from .generator import generate_password
from .logger import get_logger
from .validators import PasswordOptions

logger = get_logger(__name__)


class MainWindow(QMainWindow):
    """
    Main application window for the Advanced Password Generator.

    Provides a complete GUI for password generation with all controls
    and placeholders for event handlers.
    """

    def __init__(self) -> None:
        """
        Initialize the main window.

        Sets up the UI components, shortcuts, and logging.
        """
        super().__init__()

        self.logger = get_logger(__name__)

        self.setWindowTitle("Advanced Password Generator")
        self.setGeometry(100, 100, 500, 450)  # Increased height for new controls

        self.user_presets = self.load_user_presets()

        self.setup_ui()
        self.setup_shortcuts()

        self.logger.info("Main window UI initialized")

    def setup_ui(self) -> None:
        """Set up the user interface components and layout."""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)

        # Password length section
        length_layout = QHBoxLayout()
        length_layout.addWidget(QLabel("Password Length:"))

        self.length_spin = QSpinBox()
        self.length_spin.setRange(8, 128)
        self.length_spin.setValue(12)
        self.length_spin.setToolTip("Choose password length between 8 and 128 characters")
        length_layout.addWidget(self.length_spin)

        main_layout.addLayout(length_layout)

        # Character type options
        options_group = QGroupBox("Character Types")
        options_layout = QVBoxLayout(options_group)

        self.lower_check = QCheckBox("Include Lowercase (a-z)")
        self.lower_check.setChecked(True)
        self.lower_check.setToolTip("Include lowercase letters in the password")
        options_layout.addWidget(self.lower_check)

        self.upper_check = QCheckBox("Include Uppercase (A-Z)")
        self.upper_check.setChecked(True)
        self.upper_check.setToolTip("Include uppercase letters in the password")
        options_layout.addWidget(self.upper_check)

        self.digits_check = QCheckBox("Include Digits (0-9)")
        self.digits_check.setChecked(True)
        self.digits_check.setToolTip("Include numbers in the password")
        options_layout.addWidget(self.digits_check)

        self.symbols_check = QCheckBox("Include Symbols (!@#$...&)")
        self.symbols_check.setChecked(True)
        self.symbols_check.setToolTip("Include special characters in the password")
        options_layout.addWidget(self.symbols_check)

        main_layout.addWidget(options_group)

        # Presets section
        preset_layout = QHBoxLayout()
        preset_layout.addWidget(QLabel("Preset:"))

        self.preset_combo = QComboBox()
        self.preset_combo.addItems(PRESETS.keys())
        self.preset_combo.addItems(self.user_presets.keys())
        self.preset_combo.currentTextChanged.connect(self.preset_changed)
        preset_layout.addWidget(self.preset_combo)

        main_layout.addLayout(preset_layout)

        # Advanced options
        advanced_group = QGroupBox("Advanced Options")
        advanced_layout = QVBoxLayout(advanced_group)

        self.exclude_ambiguous_check = QCheckBox("Exclude ambiguous characters (0O1lI)")
        self.exclude_ambiguous_check.setToolTip("Exclude characters that can be easily confused (0, O, 1, l, I)")
        advanced_layout.addWidget(self.exclude_ambiguous_check)

        main_layout.addWidget(advanced_group)

        # Save preset button
        save_layout = QHBoxLayout()

        self.save_preset_button = QPushButton("Save Current Settings as Preset")
        self.save_preset_button.setToolTip("Save current settings as a custom preset")
        self.save_preset_button.clicked.connect(self.save_preset_clicked)
        save_layout.addWidget(self.save_preset_button)

        save_layout.addStretch()

        main_layout.addLayout(save_layout)

        # Exclude characters section
        exclude_layout = QHBoxLayout()
        exclude_layout.addWidget(QLabel("Exclude Characters:"))

        self.exclude_edit = QLineEdit()
        self.exclude_edit.setToolTip("Enter characters to exclude from password generation")
        exclude_layout.addWidget(self.exclude_edit)

        main_layout.addLayout(exclude_layout)

        # Action buttons and options
        buttons_layout = QHBoxLayout()

        self.generate_button = QPushButton("Generate Password")
        self.generate_button.setToolTip("Generate a new secure password (Ctrl+G)")
        self.generate_button.clicked.connect(self.generate_password_clicked)
        buttons_layout.addWidget(self.generate_button)

        self.copy_button = QPushButton("Copy to Clipboard")
        self.copy_button.setToolTip("Copy the generated password to clipboard (Ctrl+C)")
        self.copy_button.clicked.connect(self.copy_clicked)
        buttons_layout.addWidget(self.copy_button)

        main_layout.addLayout(buttons_layout)

        # Clipboard options
        clipboard_layout = QHBoxLayout()

        self.auto_clear_check = QCheckBox("Auto-clear clipboard after 10 seconds")
        self.auto_clear_check.setChecked(True)
        self.auto_clear_check.setToolTip("Automatically clear clipboard after copying for enhanced security")
        clipboard_layout.addWidget(self.auto_clear_check)

        clipboard_layout.addStretch()  # Push checkbox to the left

        main_layout.addLayout(clipboard_layout)

        # Generated password display
        password_layout = QHBoxLayout()
        password_layout.addWidget(QLabel("Generated Password:"))

        self.password_edit = QLineEdit()
        self.password_edit.setReadOnly(True)
        self.password_edit.setToolTip("Generated password will be displayed here")
        password_layout.addWidget(self.password_edit)

        main_layout.addLayout(password_layout)

        # Status bar
        self.status_bar = self.statusBar()
        self.status_bar.showMessage("Ready")

    def setup_shortcuts(self) -> None:
        """Set up keyboard shortcuts for common actions."""
        # Ctrl+G for generate
        generate_shortcut = QShortcut(QKeySequence("Ctrl+G"), self)
        generate_shortcut.activated.connect(self.generate_password_clicked)

        # Ctrl+C for copy
        copy_shortcut = QShortcut(QKeySequence("Ctrl+C"), self)
        copy_shortcut.activated.connect(self.copy_clicked)

    def generate_password_clicked(self) -> None:
        """
        Handle generate password button click.

        Collects UI options, validates them, generates password, and displays result.
        Shows error dialogs for validation or generation failures.
        """
        try:
            # Collect options from UI
            exclude_chars = self.exclude_edit.text()
            if self.exclude_ambiguous_check.isChecked():
                exclude_chars += AMBIGUOUS

            # Collect options from UI
            options = PasswordOptions(
                length=self.length_spin.value(),
                include_lower=self.lower_check.isChecked(),
                include_upper=self.upper_check.isChecked(),
                include_digits=self.digits_check.isChecked(),
                include_symbols=self.symbols_check.isChecked(),
                exclude_chars=exclude_chars,
                enforce_rules=True
            )

            # Validate business rules
            options.validate_options()

            # Generate password
            password = generate_password(
                length=options.length,
                include_lower=options.include_lower,
                include_upper=options.include_upper,
                include_digits=options.include_digits,
                include_symbols=options.include_symbols,
                exclude_chars=options.exclude_chars,
                enforce_rules=options.enforce_rules
            )

            # Display password
            self.password_edit.setText(password)
            self.status_bar.showMessage("Password generated successfully")
            self.logger.info("Password generated and displayed")

        except Exception as e:
            # Handle both ValidationError and ValueError
            error_msg = str(e)
            QMessageBox.warning(self, "Error", error_msg)
            self.status_bar.showMessage("Operation failed")
            self.logger.error(f"Error during password generation: {e}")

    def copy_clicked(self) -> None:
        """
        Handle copy to clipboard button click.

        Copies the generated password to clipboard, optionally with auto-clear.
        Shows transient status messages and handles errors.
        """
        try:
            password = self.password_edit.text()
            if not password:
                QMessageBox.information(self, "No Password", "Please generate a password first.")
                return

            if self.auto_clear_check.isChecked():
                copy_with_timeout(password, 10)
                status_msg = "Password copied (will auto-clear in 10s)"
                self.logger.info("Password copied with auto-clear enabled")
            else:
                copy_to_clipboard(password)
                status_msg = "Password copied to clipboard!"
                self.logger.info("Password copied without auto-clear")

            self.status_bar.showMessage(status_msg)

            # Reset status after 3 seconds
            QTimer.singleShot(3000, lambda: self.status_bar.showMessage("Ready"))

        except Exception as e:
            error_msg = f"Failed to copy to clipboard: {e}"
            QMessageBox.warning(self, "Copy Error", error_msg)
            self.status_bar.showMessage("Copy failed")
            self.logger.error(f"Copy error: {e}")

    def preset_changed(self, preset_name: str) -> None:
        """
        Handle preset selection change.

        Loads the selected preset into the UI controls.
        """
        preset = None
        if preset_name in PRESETS:
            preset = PRESETS[preset_name]
        elif preset_name in self.user_presets:
            preset = self.user_presets[preset_name]

        if preset:
            self.length_spin.setValue(preset["length"])
            self.upper_check.setChecked(preset["include_upper"])
            self.lower_check.setChecked(preset["include_lower"])
            self.digits_check.setChecked(preset["include_digits"])
            self.symbols_check.setChecked(preset["include_symbols"])
            self.status_bar.showMessage(f"Preset '{preset_name}' loaded")
            self.logger.info(f"Preset '{preset_name}' loaded")

    def save_preset_clicked(self) -> None:
        """
        Handle save preset button click.

        Saves current settings as a user preset.
        """
        name, ok = QInputDialog.getText(self, "Save Preset", "Enter preset name:")
        if ok and name:
            if name in PRESETS:
                QMessageBox.warning(self, "Invalid Name", "Cannot overwrite built-in presets.")
                return

            current = {
                "length": self.length_spin.value(),
                "include_upper": self.upper_check.isChecked(),
                "include_lower": self.lower_check.isChecked(),
                "include_digits": self.digits_check.isChecked(),
                "include_symbols": self.symbols_check.isChecked(),
            }

            self.user_presets[name] = current
            self.save_user_presets()

            if self.preset_combo.findText(name) == -1:
                self.preset_combo.addItem(name)

            self.status_bar.showMessage(f"Preset '{name}' saved")
            self.logger.info(f"Preset '{name}' saved")

    def load_user_presets(self) -> dict:
        """
        Load user presets from disk.

        Returns:
            Dictionary of user presets
        """
        config_dir = Path.home() / ".config" / "advanced_password_generator"
        config_dir.mkdir(parents=True, exist_ok=True)
        preset_file = config_dir / "user_presets.json"

        if preset_file.exists():
            try:
                with open(preset_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                self.logger.error(f"Failed to load user presets: {e}")

        return {}

    def save_user_presets(self) -> None:
        """
        Save user presets to disk.
        """
        config_dir = Path.home() / ".config" / "advanced_password_generator"
        preset_file = config_dir / "user_presets.json"

        try:
            with open(preset_file, 'w') as f:
                json.dump(self.user_presets, f, indent=2)
            self.logger.info("User presets saved")
        except Exception as e:
            self.logger.error(f"Failed to save user presets: {e}")