import logging

def setup_logger():
    logger = logging.getLogger("test_logger")
    logger.setLevel(logging.INFO)

    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")

    # Log to file
    fh = logging.FileHandler("test.log")
    fh.setFormatter(formatter)

    # Log to console
    ch = logging.StreamHandler()
    ch.setFormatter(formatter)

    logger.addHandler(fh)
    logger.addHandler(ch)

    return logger