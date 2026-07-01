"""Centralized exception definitions for KALKI."""

class KalkiError(Exception):
    """Base exception for all KALKI related errors."""
    pass

class ConfigurationError(KalkiError):
    """Raised when there is a configuration error."""
    pass

class PluginLoadError(KalkiError):
    """Raised when a plugin fails to load."""
    pass

class ServiceNotFoundError(KalkiError):
    """Raised when a requested service is not found in the registry."""
    pass

class EventBusError(KalkiError):
    """Raised when an error occurs in the event bus."""
    pass
