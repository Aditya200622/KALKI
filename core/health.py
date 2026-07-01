"""Health Check System."""

from typing import Dict, Callable, Awaitable
from .logger import get_logger

logger = get_logger(__name__)

HealthCheckCallable = Callable[[], Awaitable[bool]]

class HealthCheckSystem:
    """Manages system health checks."""
    
    def __init__(self) -> None:
        self._checks: Dict[str, HealthCheckCallable] = {}

    def register_check(self, name: str, check_func: HealthCheckCallable) -> None:
        """Register a health check component."""
        self._checks[name] = check_func

    async def check_all(self) -> bool:
        """Execute all health checks."""
        logger.info("Executing health checks...")
        all_healthy = True
        
        for name, check_func in self._checks.items():
            try:
                is_healthy = await check_func()
                if is_healthy:
                    logger.info(f"Health check '{name}': PASS")
                else:
                    logger.error(f"Health check '{name}': FAIL")
                    all_healthy = False
            except Exception as e:
                logger.error(f"Health check '{name}': ERROR ({e})")
                all_healthy = False
                
        return all_healthy
