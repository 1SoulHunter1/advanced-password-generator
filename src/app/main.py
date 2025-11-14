"""
Main entry point for the Advanced Password Generator application.

This module initializes and runs the PySide6-based GUI application.
If PySide6 is not available, you can switch to Tkinter by:
1. Installing tkinter (usually included with Python)
2. Replacing PySide6 imports with tkinter equivalents
3. Adapting the widget creation and event handling code accordingly
"""

import sys
from typing import NoReturn

try:
    from PySide6.QtWidgets import QApplication
except ImportError as e:
    print(f"PySide6 not available: {e}")
    print("To use Tkinter instead: pip install tk, then modify imports and widget code")
    sys.exit(1)

from .logger import get_logger
from .ui import MainWindow

logger = get_logger(__name__)


def main() -> NoReturn:
    """
    Main application entry point.

    Creates the QApplication, shows the main window, and starts the event loop.
    """
    try:
        app = QApplication(sys.argv)
        window = MainWindow()
        window.show()
        logger.info("App started")
        sys.exit(app.exec())
    except Exception as e:
        logger.error(f"Application failed to start: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()