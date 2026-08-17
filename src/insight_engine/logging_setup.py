"""Central logging configuration for the application."""

import logging
import sys

from insight_engine.config import get_settings

_LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
_DATE_FORMAT = "%H:%M:%S"

_NOISY_LIBRARIES = ("httpx", "httpcore", "urllib3", "chromadb")


def setup_logging() -> None:
    """Configure application-wide logging. Call once, at start-up."""
    settings = get_settings()

    logging.basicConfig(
        level=settings.log_level,
        format=_LOG_FORMAT,
        datefmt=_DATE_FORMAT,
        stream=sys.stdout,
        force=True,
    )

    for library in _NOISY_LIBRARIES:
        logging.getLogger(library).setLevel(logging.WARNING)


def get_logger(name: str) -> logging.Logger:
    """Return a module-scoped logger."""
    return logging.getLogger(name)