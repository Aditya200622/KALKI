"""Application Bootstrap."""

import asyncio
import logging
from .logger import setup_logger, get_logger
from .config import load_config, Settings
from .registry import ServiceRegistry
from .event_bus import EventBus
from .plugin_loader import PluginLoader
from .health import HealthCheckSystem
from .version import __version__

logger = get_logger(__name__)

class Application:
    """Main KALKI application container."""
    
    def __init__(self) -> None:
        self.registry = ServiceRegistry()
        self.is_running = False

    async def bootstrap(self) -> None:
        """Initialize all core services."""
        # 1. Config
        config = load_config()
        self.registry.register(Settings, config)
        
        # 2. Logger
        level = getattr(logging, config.log_level.upper(), logging.INFO)
        setup_logger(level)
        logger.info(f"Bootstrapping KALKI v{__version__}...")
        
        # 3. Event Bus
        event_bus = EventBus()
        self.registry.register(EventBus, event_bus)
        logger.info("Event Bus initialized.")
        
        # 4. Plugin Loader
        plugin_loader = PluginLoader(config.plugin_dir)
        self.registry.register(PluginLoader, plugin_loader)
        plugin_loader.load_plugins()
        
        # 5. Health Check
        health_system = HealthCheckSystem()
        self.registry.register(HealthCheckSystem, health_system)
        
        # Register basic self-check
        async def _core_health() -> bool:
            return True
        health_system.register_check("core", _core_health)
        
        logger.info("Bootstrap complete.")

    async def start(self) -> None:
        """Start the application main loop."""
        logger.info("Starting KALKI...")
        
        health_system = self.registry.resolve(HealthCheckSystem)
        if not await health_system.check_all():
            logger.error("Health checks failed. KALKI cannot start safely.")
            return

        self.is_running = True
        logger.info("KALKI is ready.")
        
        # Keep alive
        while self.is_running:
            await asyncio.sleep(1)

    async def shutdown(self) -> None:
        """Gracefully shutdown the application."""
        logger.info("Initiating graceful shutdown...")
        self.is_running = False
        await asyncio.sleep(0.5) # Allow pending events to flush
        logger.info("Shutdown complete.")
