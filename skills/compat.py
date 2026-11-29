"""Async timeout context for Python 3.10 (Ubuntu 22.04) and newer Python."""
try:
    from asyncio import timeout
except ImportError:
    from async_timeout import timeout
