import logging
import os

if not os.path.exists("logs"):
    os.makedirs("logs")


def create_logger(module_name):
    '''Function logger'''
    logger = logging.getLogger(module_name)
    logger.setLevel(logging.DEBUG)

    log_file = f"logs/{module_name}.log"
    file_handler = logging.FileHandler(log_file, mode="w", encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)

    file_formatter = logging.Formatter("%(asctime)s %(name)s %(levelname)s %(message)s")
    file_handler.setFormatter(file_formatter)

    if logger.hasHandlers():
        logger.handlers.clear()

    logger.addHandler(file_handler)
    logger.propagate = False

    return logger


utils_logger = create_logger("utils")
masks_logger = create_logger("masks")
