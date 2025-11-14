"""
Password generator module for the Advanced Password Generator.

This module provides secure password generation using Python's secrets module,
with configurable character sets and rule enforcement.
"""

import secrets
import string
from typing import List

from .config import (
    DEFAULT_LENGTH,
    DEFAULT_SYMBOLS,
    DIGITS,
    LOWERCASE,
    MAX_LENGTH,
    MIN_LENGTH,
    UPPERCASE,
)
from .logger import get_logger

logger = get_logger(__name__)


def build_charset(
    include_lower: bool = True,
    include_upper: bool = True,
    include_digits: bool = True,
    include_symbols: bool = True,
    exclude_chars: str = "",
) -> str:
    """
    Build a character set for password generation based on inclusion flags.

    Args:
        include_lower: Include lowercase letters (a-z)
        include_upper: Include uppercase letters (A-Z)
        include_digits: Include digits (0-9)
        include_symbols: Include symbols from DEFAULT_SYMBOLS
        exclude_chars: Characters to exclude from the charset

    Returns:
        A string containing all allowed characters

    Raises:
        ValueError: If no characters are available after exclusions

    Example:
        >>> charset = build_charset(include_lower=True, include_upper=False, exclude_chars="a")
        >>> "a" not in charset and "b" in charset
        True
    """
    charset_parts: List[str] = []

    if include_lower:
        charset_parts.append(LOWERCASE)
    if include_upper:
        charset_parts.append(UPPERCASE)
    if include_digits:
        charset_parts.append(DIGITS)
    if include_symbols:
        charset_parts.append(DEFAULT_SYMBOLS)

    charset = "".join(charset_parts)

    # Remove excluded characters
    if exclude_chars:
        charset = "".join(c for c in charset if c not in exclude_chars)

    if not charset:
        raise ValueError("No characters available for password generation after exclusions")

    return charset


def generate_password(
    length: int = DEFAULT_LENGTH,
    include_lower: bool = True,
    include_upper: bool = True,
    include_digits: bool = True,
    include_symbols: bool = True,
    exclude_chars: str = "",
    enforce_rules: bool = True,
) -> str:
    """
    Generate a secure random password with specified constraints.

    Uses cryptographically secure randomness from the secrets module.
    When enforce_rules is True, ensures at least one character from each
    selected character class is included.

    Args:
        length: Password length (MIN_LENGTH to MAX_LENGTH)
        include_lower: Include lowercase letters
        include_upper: Include uppercase letters
        include_digits: Include digits
        include_symbols: Include symbols
        exclude_chars: Characters to exclude
        enforce_rules: Ensure at least one char from each selected class

    Returns:
        A randomly generated password string

    Raises:
        ValueError: If length is invalid or no charset available

    Example:
        >>> pwd = generate_password(12, include_symbols=False)
        >>> len(pwd) == 12 and any(c.isdigit() for c in pwd)
        True
    """
    if not (MIN_LENGTH <= length <= MAX_LENGTH):
        raise ValueError(f"Password length must be between {MIN_LENGTH} and {MAX_LENGTH}")

    charset = build_charset(
        include_lower, include_upper, include_digits, include_symbols, exclude_chars
    )

    if enforce_rules and any([include_lower, include_upper, include_digits, include_symbols]):
        # Ensure at least one character from each selected class
        required_chars: List[str] = []

        if include_lower:
            lower_chars = [c for c in LOWERCASE if c not in exclude_chars]
            if lower_chars:
                required_chars.append(secrets.choice(lower_chars))
            else:
                raise ValueError("No lowercase characters available")

        if include_upper:
            upper_chars = [c for c in UPPERCASE if c not in exclude_chars]
            if upper_chars:
                required_chars.append(secrets.choice(upper_chars))
            else:
                raise ValueError("No uppercase characters available")

        if include_digits:
            digit_chars = [c for c in DIGITS if c not in exclude_chars]
            if digit_chars:
                required_chars.append(secrets.choice(digit_chars))
            else:
                raise ValueError("No digit characters available")

        if include_symbols:
            symbol_chars = [c for c in DEFAULT_SYMBOLS if c not in exclude_chars]
            if symbol_chars:
                required_chars.append(secrets.choice(symbol_chars))
            else:
                raise ValueError("No symbol characters available")

        # Generate remaining characters
        remaining_length = length - len(required_chars)
        password_chars = required_chars + [
            secrets.choice(charset) for _ in range(remaining_length)
        ]

        # Shuffle to avoid predictable patterns
        random = secrets.SystemRandom()
        random.shuffle(password_chars)

        password = "".join(password_chars)
    else:
        # Simple generation without rule enforcement
        password = "".join(secrets.choice(charset) for _ in range(length))

    logger.info(f"Generated password of length {length}")
    return password