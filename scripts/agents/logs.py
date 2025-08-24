import logging, sys

def setup_logging(level=logging.INFO):
    """Configure root logger with a concise format.

    Args:
        level: logging level, e.g., logging.DEBUG for verbose debugging.
    """
    logger = logging.getLogger()
    if logger.handlers:
        return logger  # already configured
    handler = logging.StreamHandler(sys.stdout)
    fmt = "[%(levelname)s] %(asctime)s | %(name)s | %(message)s"
    handler.setFormatter(logging.Formatter(fmt, datefmt="%H:%M:%S"))
    logger.addHandler(handler)
    logger.setLevel(level)
    return logger
