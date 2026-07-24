import logging

from loan_default.settings import settings


def setup_logging() -> None:
    """
    Configure the application's logging.

    This should be called only once when the application starts.
    """

    logging.basicConfig(
        level=settings.log_level,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
