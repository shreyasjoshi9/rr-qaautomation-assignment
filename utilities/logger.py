import logging
import os
from datetime import datetime


def get_logger():
    logger = logging.getLogger("test_logger")
    logger.setLevel(logging.INFO)

    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)

    log_file = os.path.join(
        log_dir,
        "test_%s.log" % datetime.now().strftime("%Y%m%d_%H%M%S")
    )

    if not logger.handlers:

        file_handler = logging.FileHandler(log_file, mode='a')
        file_handler.setLevel(logging.INFO)

        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )

        file_handler.setFormatter(formatter)

        # ONLY file handler
        logger.addHandler(file_handler)

    return logger


logger = get_logger()