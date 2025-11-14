"""
Clipboard utilities for the Advanced Password Generator.

This module provides safe clipboard operations with optional auto-clear functionality
using pyperclip and threading for secure password handling.
"""

import threading
from typing import Callable

import pyperclip

from .logger import get_logger

logger = get_logger(__name__)


def copy_to_clipboard(text: str) -> None:
    """
    Copy text to the system clipboard.

    Args:
        text: The text to copy to clipboard

    Raises:
        RuntimeError: If clipboard operations fail

    Example:
        >>> copy_to_clipboard("secure password")
    """
    try:
        pyperclip.copy(text)
        logger.info("Successfully copied text to clipboard")
    except pyperclip.PyperclipException as e:
        error_msg = f"Clipboard not available: {e}"
        logger.error(error_msg)
        raise RuntimeError(error_msg) from e
    except Exception as e:
        error_msg = f"Unexpected error copying to clipboard: {e}"
        logger.error(error_msg)
        raise RuntimeError(error_msg) from e


def copy_with_timeout(text: str, timeout_seconds: int = 10) -> None:
    """
    Copy text to clipboard with automatic clearing after timeout.

    This function copies the text to clipboard and starts a background timer
    that will clear the clipboard after the specified timeout to enhance security.

    Args:
        text: The text to copy to clipboard
        timeout_seconds: Seconds to wait before clearing clipboard (default: 10)

    Raises:
        RuntimeError: If clipboard operations fail
        ValueError: If timeout_seconds is not positive

    Example:
        >>> copy_with_timeout("temporary password", 30)
    """
    if timeout_seconds <= 0:
        raise ValueError("timeout_seconds must be positive")

    # Copy the text first
    copy_to_clipboard(text)

    def clear_clipboard() -> None:
        """Clear the clipboard by copying empty string."""
        try:
            pyperclip.copy("")
            logger.info(f"Automatically cleared clipboard after {timeout_seconds} seconds")
        except pyperclip.PyperclipException as e:
            logger.error(f"Failed to clear clipboard: {e}")
        except Exception as e:
            logger.error(f"Unexpected error clearing clipboard: {e}")

    # Start timer to clear clipboard after timeout
    timer = threading.Timer(timeout_seconds, clear_clipboard)
    timer.daemon = True  # Allow program to exit even if timer is running
    timer.start()

    logger.info(f"Clipboard will auto-clear in {timeout_seconds} seconds")