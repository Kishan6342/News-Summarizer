import logging
import os
from logging.handlers import RotatingFileHandler

def setup_logger(name: str, log_file: str, level: int = logging.INFO) -> logging.Logger:
    os.makedirs("logs", exist_ok=True)
    logger = logging.getLogger(name)
    logger.setLevel(level)
    if logger.handlers:
        return logger

    fh = RotatingFileHandler(f"logs/{log_file}", maxBytes=10*1024*1024, backupCount=5, encoding="utf-8")
    ch = logging.StreamHandler()
    fmt = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    fh.setFormatter(fmt)
    ch.setFormatter(fmt)
    logger.addHandler(fh)
    logger.addHandler(ch)
    return logger

api_logger = setup_logger("api", "api.log")
summarizer_logger = setup_logger("summarizer", "summarizer.log")
main_logger = setup_logger("main", "main.log")
