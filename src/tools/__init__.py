"""
LLM Tools package demonstrating the callback analogy.

This package contains custom tool implementations that showcase
how LLM Tools function similarly to traditional programming callbacks.
"""

from .basic_tools import CalculatorTool, WeatherTool, SearchTool
from .enhanced_inventory_tool import EnhancedInventoryTool

__all__ = [
    'CalculatorTool',
    'WeatherTool', 
    'SearchTool',
    'EnhancedInventoryTool'
]
