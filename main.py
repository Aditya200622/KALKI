"""CLI entry point for KALKI."""

import asyncio
import signal
import sys
from core.bootstrap import Application

async def main() -> None:
    app = Application()
    
    # Handle graceful shutdown
    loop = asyncio.get_running_loop()
    
    def handle_signal(sig) -> None: # type: ignore
        print(f"\\nReceived signal {sig}, shutting down...")
        asyncio.create_task(app.shutdown())

    # Windows doesn't fully support all Unix signals, but SIGINT works for Ctrl+C
    try:
        loop.add_signal_handler(signal.SIGINT, lambda: handle_signal(signal.SIGINT))
        loop.add_signal_handler(signal.SIGTERM, lambda: handle_signal(signal.SIGTERM))
    except NotImplementedError:
        # Fallback for Windows
        signal.signal(signal.SIGINT, lambda sig, frame: handle_signal(sig))
        signal.signal(signal.SIGTERM, lambda sig, frame: handle_signal(sig))

    await app.bootstrap()
    await app.start()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f"Fatal error: {e}", file=sys.stderr)
        sys.exit(1)
