import logging

logger = logging.getLogger("utils")


def some_function(success=True):
    '''Function with success utils'''
    if success:
        logger.info("Success in module 'utils'")
    else:
        logger.error("Error in module 'utils'")
