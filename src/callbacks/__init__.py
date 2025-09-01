"""
Traditional callback patterns for comparison with LLM Tools.

This package contains examples of traditional programming callbacks
to demonstrate the conceptual similarities with LLM Tools.
"""

from .basic_callbacks import BasicCallbacks
from .callback_chains import CallbackChain
from .async_callbacks import AsyncCallbacks

__all__ = [
    'BasicCallbacks',
    'CallbackChain', 
    'AsyncCallbacks'
]
