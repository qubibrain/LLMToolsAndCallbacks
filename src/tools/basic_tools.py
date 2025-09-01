"""
Basic LLM Tools demonstrating the callback analogy.

These tools represent simple, stateless functions that the LLM can invoke,
similar to basic callback functions in traditional programming.
"""

import json
import requests
from typing import Dict, Any, Optional
from pydantic import BaseModel, Field


class CalculatorTool:
    """
    A simple calculator tool - like a basic callback function.
    
    This tool performs mathematical operations, demonstrating how
    LLM Tools can encapsulate specific functionality just like callbacks.
    """
    
    def __init__(self):
        self.name = "calculator"
        self.description = "Performs basic mathematical operations"
        
    def execute(self, operation: str, a: float, b: float) -> Dict[str, Any]:
        """
        Execute a mathematical operation.
        
        Args:
            operation: The operation to perform (add, subtract, multiply, divide)
            a: First number
            b: Second number
            
        Returns:
            Dictionary with result and metadata
        """
        try:
            if operation == "add":
                result = a + b
            elif operation == "subtract":
                result = a - b
            elif operation == "multiply":
                result = a * b
            elif operation == "divide":
                if b == 0:
                    raise ValueError("Division by zero")
                result = a / b
            else:
                raise ValueError(f"Unknown operation: {operation}")
                
            return {
                "success": True,
                "result": result,
                "operation": operation,
                "inputs": {"a": a, "b": b}
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "operation": operation,
                "inputs": {"a": a, "b": b}
            }


class WeatherTool:
    """
    A weather lookup tool - demonstrating external API calls.
    
    This tool shows how LLM Tools can handle external dependencies,
    similar to callbacks that make network requests.
    """
    
    def __init__(self, api_key: Optional[str] = None):
        self.name = "weather"
        self.description = "Gets current weather information for a location"
        self.api_key = api_key or "demo_key"  # In real usage, use actual API key
        
    def execute(self, location: str) -> Dict[str, Any]:
        """
        Get weather information for a location.
        
        Args:
            location: City name or coordinates
            
        Returns:
            Dictionary with weather data or error information
        """
        try:
            # Simulated weather API call
            # In a real implementation, this would call an actual weather API
            weather_data = {
                "location": location,
                "temperature": 22.5,
                "condition": "Partly Cloudy",
                "humidity": 65,
                "wind_speed": 12.3
            }
            
            return {
                "success": True,
                "data": weather_data
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "location": location
            }


class SearchTool:
    """
    A search tool - demonstrating information retrieval.
    
    This tool shows how LLM Tools can provide access to external
    information sources, similar to callbacks that query databases.
    """
    
    def __init__(self):
        self.name = "search"
        self.description = "Searches for information on a given topic"
        
    def execute(self, query: str, max_results: int = 5) -> Dict[str, Any]:
        """
        Search for information on a given query.
        
        Args:
            query: Search query
            max_results: Maximum number of results to return
            
        Returns:
            Dictionary with search results
        """
        try:
            # Simulated search results
            # In a real implementation, this would call a search API
            results = [
                {
                    "title": f"Result 1 for: {query}",
                    "snippet": f"This is a sample result about {query}...",
                    "url": f"https://example.com/result1"
                },
                {
                    "title": f"Result 2 for: {query}",
                    "snippet": f"Another result discussing {query}...",
                    "url": f"https://example.com/result2"
                }
            ][:max_results]
            
            return {
                "success": True,
                "query": query,
                "results": results,
                "total_results": len(results)
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "query": query
            }
