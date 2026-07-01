"""Structured asynchronous logging configuration."""

import logging
import json
import sys
from datetime import datetime
from typing import Any

class JSONFormatter(logging.Formatter):
    """Formatter that outputs JSON strings."""
    def format(self, record: logging.LogRecord) -> str:
        log_obj = {
            "timestamp": datetime.fromtimestamp(record.created).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        if record.exc_info:
            log_obj["exception"] = self.formatException(record.exc_info)
        return json.dumps(log_obj)

def setup_logger(level: int = logging.INFO) -> logging.Logger:
    """Sets up the root logger with structured JSON formatting."""
    logger = logging.getLogger("kalki")
    logger.setLevel(level)
    
    # Avoid duplicate handlers if setup is called multiple times
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(JSONFormatter())
        logger.addHandler(handler)
        
    return logger

def get_logger(name: str) -> logging.Logger:
    """Gets a named child logger."""
    return logging.getLogger(f"kalki.{name}")
