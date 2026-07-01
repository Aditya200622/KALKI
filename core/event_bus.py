"""Basic asyncio-based pub/sub Event Bus implementation."""

import asyncio
from typing import Any, Callable, Dict, List, Awaitable

EventHandler = Callable[[Any], Awaitable[None]]

class EventBus:
    """Central event bus for asynchronous communication between components."""
    
    def __init__(self) -> None:
        self._subscribers: Dict[str, List[EventHandler]] = {}

    def subscribe(self, event_type: str, handler: EventHandler) -> None:
        """Subscribe an async handler to an event type."""
        if event_type not in self._subscribers:
            self._subscribers[event_type] = []
        self._subscribers[event_type].append(handler)

    async def publish(self, event_type: str, data: Any = None) -> None:
        """Publish an event to all subscribers asynchronously."""
        if event_type in self._subscribers:
            tasks = []
            for handler in self._subscribers[event_type]:
                tasks.append(asyncio.create_task(handler(data)))
            if tasks:
                await asyncio.gather(*tasks)
