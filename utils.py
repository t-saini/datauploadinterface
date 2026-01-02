import logging
from collections import deque

def create_deque_logger(log_buffer: deque):
    handler = logging.Handler()
    def functional_emit(record):
        msg = handler.format(record)
        log_buffer.append(msg)
    handler.emit = functional_emit
    return handler

def setup_logger(name=None, max_lines=100):
    """
    Configures the logger and returns the buffer.
    """
    log_buffer = deque(maxlen=max_lines)
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        handler = create_deque_logger(log_buffer)
        formatter = logging.Formatter('[%(levelname)s] - %(asctime)s :: %(message)s', datefmt='%Y-%m-%d %H:%M:%S')
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    return logger, log_buffer