"""
Unit tests for the password generator module.

Tests cover charset building, password generation, rule enforcement,
length validation, and character exclusion.
"""

import pytest
import string

from src.app.generator import build_charset, generate_password
from src.app.config import (
    DEFAULT_LENGTH,
    DEFAULT_SYMBOLS,
    DIGITS,
    LOWERCASE,
    MAX_LENGTH,
    MIN_LENGTH,
    UPPERCASE,
)


class TestBuildCharset:
    """Test cases for build_charset function."""

    def test_full_charset(self):
        """Test building charset with all character types."""
        charset = build_charset(True, True, True, True)
        expected = LOWERCASE + UPPERCASE + DIGITS + DEFAULT_SYMBOLS
        assert set(charset) == set(expected)

    def test_partial_charset(self):
        """Test building charset with only some character types."""
        charset = build_charset(include_lower=True, include_upper=False, include_digits=False, include_symbols=False)
        assert charset == LOWERCASE
        assert all(c.islower() for c in charset)

    def test_exclude_chars(self):
        """Test excluding specific characters."""
        exclude = "abc123"
        charset = build_charset(True, True, True, True, exclude_chars=exclude)
        assert "a" not in charset
        assert "b" not in charset
        assert "c" not in charset
        assert "1" not in charset
        assert "2" not in charset
        assert "3" not in charset

    def test_empty_charset_error(self):
        """Test error when no characters available."""
        with pytest.raises(ValueError, match="No characters available"):
            build_charset(False, False, False, False)

    def test_exclude_all_error(self):
        """Test error when all characters are excluded."""
        all_chars = LOWERCASE + UPPERCASE + DIGITS + DEFAULT_SYMBOLS
        with pytest.raises(ValueError, match="No characters available"):
            build_charset(True, True, True, True, exclude_chars=all_chars)


class TestGeneratePassword:
    """Test cases for generate_password function."""

    def test_default_parameters(self):
        """Test password generation with default parameters."""
        pwd = generate_password()
        assert len(pwd) == DEFAULT_LENGTH
        assert any(c.islower() for c in pwd)
        assert any(c.isupper() for c in pwd)
        assert any(c.isdigit() for c in pwd)
        assert any(c in DEFAULT_SYMBOLS for c in pwd)

    def test_custom_length(self):
        """Test password generation with custom length."""
        length = 20
        pwd = generate_password(length=length)
        assert len(pwd) == length

    def test_length_too_short(self):
        """Test error for password length below minimum."""
        with pytest.raises(ValueError, match=f"between {MIN_LENGTH} and {MAX_LENGTH}"):
            generate_password(length=MIN_LENGTH - 1)

    def test_length_too_long(self):
        """Test error for password length above maximum."""
        with pytest.raises(ValueError, match=f"between {MIN_LENGTH} and {MAX_LENGTH}"):
            generate_password(length=MAX_LENGTH + 1)

    def test_no_symbols(self):
        """Test password generation without symbols."""
        pwd = generate_password(include_symbols=False)
        assert not any(c in DEFAULT_SYMBOLS for c in pwd)
        assert any(c.islower() for c in pwd)
        assert any(c.isupper() for c in pwd)
        assert any(c.isdigit() for c in pwd)

    def test_only_digits(self):
        """Test password generation with only digits."""
        pwd = generate_password(
            include_lower=False, include_upper=False, include_digits=True, include_symbols=False
        )
        assert all(c.isdigit() for c in pwd)

    def test_exclude_chars(self):
        """Test excluding specific characters from password."""
        exclude = "aA1!"
        pwd = generate_password(exclude_chars=exclude)
        assert "a" not in pwd
        assert "A" not in pwd
        assert "1" not in pwd
        assert "!" not in pwd

    def test_enforce_rules_true(self):
        """Test that rules are enforced when enforce_rules=True."""
        pwd = generate_password(length=12, enforce_rules=True)
        assert any(c.islower() for c in pwd)
        assert any(c.isupper() for c in pwd)
        assert any(c.isdigit() for c in pwd)
        assert any(c in DEFAULT_SYMBOLS for c in pwd)

    def test_enforce_rules_false(self):
        """Test that rules are not enforced when enforce_rules=False."""
        # This might occasionally fail due to randomness, but should pass most of the time
        pwd = generate_password(
            length=100, include_symbols=False, enforce_rules=False
        )
        # With length 100, it's extremely unlikely not to have all types
        assert any(c.islower() for c in pwd)
        assert any(c.isupper() for c in pwd)
        assert any(c.isdigit() for c in pwd)

    def test_rule_enforcement_with_exclusions(self):
        """Test rule enforcement when some characters are excluded."""
        # Exclude all lowercase 'a' but ensure lowercase is still included
        pwd = generate_password(exclude_chars="a", enforce_rules=True)
        assert "a" not in pwd
        assert any(c.islower() for c in pwd)
        assert any(c.isupper() for c in pwd)
        assert any(c.isdigit() for c in pwd)
        assert any(c in DEFAULT_SYMBOLS for c in pwd)

    def test_insufficient_charset_for_rules(self):
        """Test error when charset is insufficient for rule enforcement."""
        # Try to generate password requiring uppercase but exclude all uppercase
        with pytest.raises(ValueError, match="No characters available for password generation after exclusions"):
            generate_password(
                include_lower=False,
                include_upper=True,
                include_digits=False,
                include_symbols=False,
                exclude_chars=UPPERCASE,
                enforce_rules=True
            )

    def test_password_uniqueness(self):
        """Test that generated passwords are unique (with high probability)."""
        passwords = [generate_password(length=16) for _ in range(10)]
        # Check that not all passwords are identical (very unlikely)
        assert len(set(passwords)) > 1

    def test_password_contains_only_allowed_chars(self):
        """Test that password contains only characters from the allowed set."""
        pwd = generate_password(include_symbols=False, exclude_chars="xyz")
        allowed = set(LOWERCASE + UPPERCASE + DIGITS)
        excluded = set("xyz")
        assert all(c in allowed for c in pwd)
        assert not any(c in excluded for c in pwd)