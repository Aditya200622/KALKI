"""Service Registry for Dependency Injection."""

from typing import Any, Dict, Type, TypeVar
from .exceptions import ServiceNotFoundError

T = TypeVar('T')

class ServiceRegistry:
    """A simple dependency injection container."""
    
    def __init__(self) -> None:
        self._services: Dict[Type[Any], Any] = {}

    def register(self, service_type: Type[T], instance: T) -> None:
        """Register a service instance for a specific type."""
        self._services[service_type] = instance

    def resolve(self, service_type: Type[T]) -> T:
        """Resolve a service instance by type."""
        if service_type not in self._services:
            raise ServiceNotFoundError(f"Service '{service_type.__name__}' not found in registry.")
        return self._services[service_type]
