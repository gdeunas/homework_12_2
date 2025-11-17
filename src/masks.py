import logging

logger = logging.getLogger("masks")


def another_function(success=True):
    if success:
        logger.info("Success in module 'masks'")
    else:
        logger.error("Error in module 'masks'")
