"""
Unit tests for the validators module.

Tests cover pydantic model validation, business rule validation,
and error message accuracy.
"""

import pytest
from pydantic import ValidationError

from src.app.validators import PasswordOptions
from src.app.config import (
    DEFAULT_LENGTH,
    DEFAULT_SYMBOLS,
    DIGITS,
    LOWERCASE,
    MAX_LENGTH,
    MIN_LENGTH,
    UPPERCASE,
)


class TestPasswordOptionsValidation:
    """Test cases for PasswordOptions pydantic model validation."""

    def test_default_values(self):
        """Test that default values are set correctly."""
        options = PasswordOptions()
        assert options.length == DEFAULT_LENGTH
        assert options.include_lower is True
        assert options.include_upper is True
        assert options.include_digits is True
        assert options.include_symbols is True
        assert options.exclude_chars == ""
        assert options.enforce_rules is True
        assert options.preset_name is None

    def test_valid_custom_values(self):
        """Test that valid custom values are accepted."""
        options = PasswordOptions(
            length=20,
            include_lower=True,
            include_upper=False,
            include_digits=True,
            include_symbols=False,
            exclude_chars="a1",
            enforce_rules=False,
            preset_name="basic"
        )
        assert options.length == 20
        assert options.include_upper is False
        assert options.include_symbols is False
        assert options.exclude_chars == "a1"
        assert options.enforce_rules is False
        assert options.preset_name == "basic"

    def test_invalid_length_too_short(self):
        """Test error for length below minimum."""
        with pytest.raises(ValidationError) as exc_info:
            PasswordOptions(length=MIN_LENGTH - 1)
        assert "greater than or equal to" in str(exc_info.value)

    def test_invalid_length_too_long(self):
        """Test error for length above maximum."""
        with pytest.raises(ValidationError) as exc_info:
            PasswordOptions(length=MAX_LENGTH + 1)
        assert "less than or equal to" in str(exc_info.value)

    def test_invalid_exclude_chars(self):
        """Test error for invalid characters in exclude_chars."""
        with pytest.raises(ValidationError) as exc_info:
            PasswordOptions(exclude_chars="invalid char")
        assert "Exclude characters must be from allowed set" in str(exc_info.value)

    def test_valid_exclude_chars(self):
        """Test that valid exclude_chars are accepted."""
        options = PasswordOptions(exclude_chars="aA1!")
        assert options.exclude_chars == "aA1!"


class TestValidateOptions:
    """Test cases for the validate_options business rule validation."""

    def test_valid_options(self):
        """Test that valid options pass validation."""
        options = PasswordOptions()
        # Should not raise
        options.validate_options()

    def test_no_character_types_selected(self):
        """Test error when no character types are selected."""
        options = PasswordOptions(
            include_lower=False,
            include_upper=False,
            include_digits=False,
            include_symbols=False
        )
        with pytest.raises(ValueError, match="At least one character type must be selected"):
            options.validate_options()

    def test_insufficient_lowercase_chars(self):
        """Test error when no lowercase characters available."""
        options = PasswordOptions(
            include_upper=False,
            include_digits=False,
            include_symbols=False,
            exclude_chars=LOWERCASE,
            enforce_rules=True
        )
        with pytest.raises(ValueError, match="No lowercase characters available after exclusions"):
            options.validate_options()

    def test_insufficient_uppercase_chars(self):
        """Test error when no uppercase characters available."""
        options = PasswordOptions(
            include_lower=False,
            include_digits=False,
            include_symbols=False,
            exclude_chars=UPPERCASE,
            enforce_rules=True
        )
        with pytest.raises(ValueError, match="No uppercase characters available after exclusions"):
            options.validate_options()

    def test_insufficient_digit_chars(self):
        """Test error when no digit characters available."""
        options = PasswordOptions(
            include_lower=False,
            include_upper=False,
            include_symbols=False,
            exclude_chars=DIGITS,
            enforce_rules=True
        )
        with pytest.raises(ValueError, match="No digit characters available after exclusions"):
            options.validate_options()

    def test_insufficient_symbol_chars(self):
        """Test error when no symbol characters available."""
        options = PasswordOptions(
            include_lower=False,
            include_upper=False,
            include_digits=False,
            exclude_chars=DEFAULT_SYMBOLS,
            enforce_rules=True
        )
        with pytest.raises(ValueError, match="No symbol characters available after exclusions"):
            options.validate_options()

    def test_enforce_rules_false_allows_insufficient_chars(self):
        """Test that enforce_rules=False allows insufficient characters."""
        options = PasswordOptions(
            include_lower=False,
            include_upper=False,
            include_digits=False,
            include_symbols=True,
            exclude_chars=DEFAULT_SYMBOLS,
            enforce_rules=False
        )
        # Should not raise because rules are not enforced
        options.validate_options()

    def test_partial_exclusions_allowed(self):
        """Test that partial exclusions are allowed if some chars remain."""
        options = PasswordOptions(
            exclude_chars="aA1!",
            enforce_rules=True
        )
        # Should not raise because some chars of each type remain
        options.validate_options()

    def test_preset_name_optional(self):
        """Test that preset_name is optional."""
        options = PasswordOptions(preset_name="basic")
        assert options.preset_name == "basic"

        options_no_preset = PasswordOptions()
        assert options_no_preset.preset_name is None