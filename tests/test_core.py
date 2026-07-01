"""Tests for KALKI Foundation."""

import pytest
import asyncio
from core.event_bus import EventBus
from core.registry import ServiceRegistry
from core.exceptions import ServiceNotFoundError
from core.config import load_config, Settings

@pytest.mark.asyncio
async def test_event_bus():
    bus = EventBus()
    received = []

    async def handler(data):
        received.append(data)

    bus.subscribe("test_event", handler)
    await bus.publish("test_event", "hello")
    
    # Wait briefly for tasks to finish (gather handles this, but just in case)
    assert len(received) == 1
    assert received[0] == "hello"

def test_service_registry():
    registry = ServiceRegistry()
    
    class DummyService:
        pass
        
    instance = DummyService()
    registry.register(DummyService, instance)
    
    resolved = registry.resolve(DummyService)
    assert resolved is instance
    
    with pytest.raises(ServiceNotFoundError):
        registry.resolve(str)

def test_config():
    config = load_config()
    assert isinstance(config, Settings)
    assert config.env in ["development", "production", "test"] or isinstance(config.env, str)
