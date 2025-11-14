"""
Logger factory for the Advanced Password Generator.

This module provides a centralized logging configuration with a factory function
to create configured loggers. All logging avoids sensitive information like passwords.
"""

import logging
from typing import Optional


def get_logger(name: str, level: Optional[int] = None) -> logging.Logger:
    """
    Get a configured logger instance.

    Creates or returns an existing logger with consistent formatting and console output.
    The logger is configured with a StreamHandler and appropriate formatting.
    Sensitive information (like passwords) should never be logged.

    Args:
        name: The name for the logger (usually __name__)
        level: Optional logging level (defaults to INFO)

    Returns:
        A configured logging.Logger instance

    Example:
        >>> logger = get_logger(__name__)
        >>> logger.info("Application started")
    """
    logger = logging.getLogger(name)

    # Only configure if not already configured
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

        # Set level (default to INFO if not specified)
        logger.setLevel(level or logging.INFO)

        # Prevent propagation to avoid duplicate messages
        logger.propagate = False

    return logger