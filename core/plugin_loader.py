"""Plugin Registry and Loader."""

import os
from typing import List
from .logger import get_logger

logger = get_logger(__name__)

class PluginLoader:
    """Handles discovery and loading of plugins."""
    
    def __init__(self, plugin_dir: str) -> None:
        self.plugin_dir = plugin_dir
        self.plugins: List[str] = []

    def load_plugins(self) -> None:
        """Scans the plugin directory and loads found plugins (stub)."""
        logger.info(f"Scanning for plugins in {self.plugin_dir}...")
        
        if not os.path.exists(self.plugin_dir):
            logger.warning(f"Plugin directory {self.plugin_dir} does not exist. Creating it.")
            os.makedirs(self.plugin_dir, exist_ok=True)
            return

        # Simplified logic for M1: just list directories
        for entry in os.listdir(self.plugin_dir):
            full_path = os.path.join(self.plugin_dir, entry)
            if os.path.isdir(full_path) and not entry.startswith("__"):
                self.plugins.append(entry)
                logger.info(f"Found plugin: {entry}")
                
        logger.info(f"Loaded {len(self.plugins)} plugins.")
