"""
Configuration constants and presets for the Advanced Password Generator.

This module defines all configuration constants, character sets, and password generation presets
used throughout the application.
"""

from typing import Dict, TypedDict


# Password length constraints
DEFAULT_LENGTH: int = 12
MIN_LENGTH: int = 8
MAX_LENGTH: int = 128

# Character sets
UPPERCASE: str = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LOWERCASE: str = "abcdefghijklmnopqrstuvwxyz"
DIGITS: str = "0123456789"
DEFAULT_SYMBOLS: str = "!@#$%^&*()_+-=[]{}|;:,.<>?"
AMBIGUOUS: str = "0O1lI"  # Characters that can be easily confused


class PasswordPreset(TypedDict):
    """
    Type definition for password generation presets.

    Attributes:
        length: The desired password length
        include_upper: Whether to include uppercase letters
        include_lower: Whether to include lowercase letters
        include_digits: Whether to include digits
        include_symbols: Whether to include symbols
    """
    length: int
    include_upper: bool
    include_lower: bool
    include_digits: bool
    include_symbols: bool


# Predefined password generation presets
PRESETS: Dict[str, PasswordPreset] = {
    "high_entropy": {
        "length": 32,
        "include_upper": True,
        "include_lower": True,
        "include_digits": True,
        "include_symbols": True,
    },
    "memorable": {
        "length": 16,
        "include_upper": True,
        "include_lower": True,
        "include_digits": True,
        "include_symbols": False,
    },
    "pin": {
        "length": 6,
        "include_upper": False,
        "include_lower": False,
        "include_digits": True,
        "include_symbols": False,
    },
    "passphrase": {
        "length": 20,
        "include_upper": True,
        "include_lower": True,
        "include_digits": False,
        "include_symbols": False,
    },
}