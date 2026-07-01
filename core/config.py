"""Settings Manager and Configuration Loader."""

import os
from dataclasses import dataclass
from typing import Optional

@dataclass
class Settings:
    """Core settings for KALKI."""
    env: str
    log_level: str
    plugin_dir: str

def load_config() -> Settings:
    """Loads configuration from environment variables with defaults."""
    return Settings(
        env=os.getenv("KALKI_ENV", "development"),
        log_level=os.getenv("KALKI_LOG_LEVEL", "INFO"),
        plugin_dir=os.getenv("KALKI_PLUGIN_DIR", "plugins")
    )
