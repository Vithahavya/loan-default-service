import logging

from loan_default.logging_conf import setup_logging

setup_logging()

logger = logging.getLogger(__name__)


def main() -> None:
    logger.info("Loan Default Service started")


if __name__ == "__main__":
    main()
