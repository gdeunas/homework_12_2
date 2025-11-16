import os
import logging


if not os.path.exists('logs'):
    os.makedirs('logs')

LOG_FORMAT = '%(asctime)s - %(name)s %(levelname)s - %(message)s'
DATE_FORMAT =  '%Y-%m-%d %H:%M:%S'


def get_logger(module_name):


    return logger


masks_logger = get_logger('masks')
utils_logger = get_logger('utils')

masks_logger.info('Start module masks')
utils_logger.error('Error in module utils')
