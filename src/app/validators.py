"""
Pydantic models and validators for password generation options.

This module defines data models with validation for password generation parameters,
ensuring user inputs meet security and usability requirements.
"""

from typing import Optional

from pydantic import BaseModel, Field, ValidationError, field_validator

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


class PasswordOptions(BaseModel):
    """
    Pydantic model for password generation options with built-in validation.

    This model validates user inputs for password generation, ensuring length bounds,
    character type selections, and exclusion rules are met.

    Attributes:
        length: Password length (8-128)
        include_lower: Include lowercase letters
        include_upper: Include uppercase letters
        include_digits: Include digits
        include_symbols: Include symbols
        exclude_chars: Characters to exclude
        enforce_rules: Enforce at least one char per selected type
        preset_name: Optional preset name for quick configuration

    Example:
        >>> options = PasswordOptions(length=16, include_symbols=False)
        >>> options.validate_options()
    """

    length: int = Field(default=DEFAULT_LENGTH, ge=MIN_LENGTH, le=MAX_LENGTH)
    include_lower: bool = Field(default=True)
    include_upper: bool = Field(default=True)
    include_digits: bool = Field(default=True)
    include_symbols: bool = Field(default=True)
    exclude_chars: str = Field(default="")
    enforce_rules: bool = Field(default=True)
    preset_name: Optional[str] = Field(default=None)

    @field_validator('exclude_chars')
    def validate_exclude_chars(cls, v: str) -> str:
        """
        Validate that exclude_chars contains only valid characters.

        Args:
            v: The exclude_chars string to validate

        Returns:
            The validated string

        Raises:
            ValueError: If exclude_chars contains invalid characters
        """
        allowed_chars = UPPERCASE + LOWERCASE + DIGITS + DEFAULT_SYMBOLS
        invalid_chars = [c for c in v if c not in allowed_chars]
        if invalid_chars:
            raise ValueError(
                f"Exclude characters must be from allowed set. Invalid: {''.join(invalid_chars)}"
            )
        return v

    def validate_options(self) -> None:
        """
        Validate business rules for password options.

        Checks that at least one character type is selected and that
        sufficient characters are available for rule enforcement.

        Raises:
            ValueError: If validation fails with descriptive message
        """
        # Check that at least one character type is selected
        if not any([self.include_lower, self.include_upper, self.include_digits, self.include_symbols]):
            raise ValueError("At least one character type must be selected")

        # If enforcing rules, check availability of characters for each type
        if self.enforce_rules:
            available_lower = (
                [c for c in LOWERCASE if c not in self.exclude_chars] if self.include_lower else []
            )
            available_upper = (
                [c for c in UPPERCASE if c not in self.exclude_chars] if self.include_upper else []
            )
            available_digits = (
                [c for c in DIGITS if c not in self.exclude_chars] if self.include_digits else []
            )
            available_symbols = (
                [c for c in DEFAULT_SYMBOLS if c not in self.exclude_chars] if self.include_symbols else []
            )

            if self.include_lower and not available_lower:
                raise ValueError("No lowercase characters available after exclusions")
            if self.include_upper and not available_upper:
                raise ValueError("No uppercase characters available after exclusions")
            if self.include_digits and not available_digits:
                raise ValueError("No digit characters available after exclusions")
            if self.include_symbols and not available_symbols:
                raise ValueError("No symbol characters available after exclusions")

        logger.info("Password options validated successfully")