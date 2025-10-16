import logging
from logging.handlers import RotatingFileHandler

def get_logger(name: str = "TextEncryptionSystem"):
    """
    Configure and return a logger.
    - Rotates log files to avoid huge files.
    - Writes to console and to a file (encryption.log).
    """

    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.INFO)

        # Rotating file handler keeps file sizes manageable
        file_handler = RotatingFileHandler("encryption.log", maxBytes=5_000_000, backupCount=3)
        file_handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))

        # Console output
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(logging.Formatter("%(levelname)s - %(message)s"))

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger