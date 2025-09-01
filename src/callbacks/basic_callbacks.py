"""
Basic callback examples demonstrating traditional programming patterns.

These examples show how traditional callbacks work, providing a foundation
for comparing them with LLM Tools.
"""

from typing import Callable, Any, Dict, List
import time


class BasicCallbacks:
    """
    Demonstrates basic callback patterns in traditional programming.
    
    This class shows how callbacks are used to pass functions as arguments,
    similar to how LLM Tools are passed to LLMs for execution.
    """
    
    @staticmethod
    def calculator_callback(operation: str, a: float, b: float) -> float:
        """
        A simple calculator callback function.
        
        This is the traditional programming equivalent of the CalculatorTool.
        """
        if operation == "add":
            return a + b
        elif operation == "subtract":
            return a - b
        elif operation == "multiply":
            return a * b
        elif operation == "divide":
            if b == 0:
                raise ValueError("Division by zero")
            return a / b
        else:
            raise ValueError(f"Unknown operation: {operation}")
    
    @staticmethod
    def weather_callback(location: str) -> Dict[str, Any]:
        """
        A weather lookup callback function.
        
        This is the traditional programming equivalent of the WeatherTool.
        """
        # Simulated weather data
        weather_data = {
            "location": location,
            "temperature": 22.5,
            "condition": "Partly Cloudy",
            "humidity": 65,
            "wind_speed": 12.3
        }
        return weather_data
    
    @staticmethod
    def search_callback(query: str, max_results: int = 5) -> List[Dict[str, Any]]:
        """
        A search callback function.
        
        This is the traditional programming equivalent of the SearchTool.
        """
        # Simulated search results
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
        ]
        return results[:max_results]
    
    @staticmethod
    def execute_with_callback(func: Callable, *args, **kwargs) -> Any:
        """
        Execute a function with error handling - similar to how LLMs execute tools.
        
        This demonstrates how traditional programming handles function execution
        with error handling, similar to how LLMs handle tool execution.
        """
        try:
            result = func(*args, **kwargs)
            return {
                "success": True,
                "result": result,
                "function_name": func.__name__
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "function_name": func.__name__
            }
    
    @staticmethod
    def callback_with_logging(func: Callable, *args, **kwargs) -> Any:
        """
        Execute a callback with logging - showing how callbacks can be enhanced.
        
        This demonstrates how callbacks can be wrapped with additional functionality,
        similar to how LLM Tools can have metadata and logging.
        """
        print(f"Executing callback: {func.__name__}")
        print(f"Arguments: {args}, {kwargs}")
        
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        
        print(f"Callback completed in {end_time - start_time:.4f} seconds")
        print(f"Result: {result}")
        
        return result


def demonstrate_basic_callbacks():
    """
    Demonstrate basic callback usage patterns.
    
    This function shows how traditional callbacks work and can be compared
    to LLM Tools usage patterns.
    """
    callbacks = BasicCallbacks()
    
    # Example 1: Direct callback execution
    print("=== Direct Callback Execution ===")
    result = callbacks.calculator_callback("add", 5, 3)
    print(f"5 + 3 = {result}")
    
    # Example 2: Callback execution with error handling
    print("\n=== Callback with Error Handling ===")
    result = callbacks.execute_with_callback(
        callbacks.calculator_callback, "divide", 10, 0
    )
    print(f"Error handling result: {result}")
    
    # Example 3: Callback with logging
    print("\n=== Callback with Logging ===")
    result = callbacks.callback_with_logging(
        callbacks.weather_callback, "New York"
    )
    
    # Example 4: Callback passed as argument
    print("\n=== Callback as Argument ===")
    def process_data(data_processor: Callable, data: str):
        """Function that takes a callback as an argument."""
        return data_processor(data)
    
    search_results = process_data(
        callbacks.search_callback, "machine learning"
    )
    print(f"Search results: {search_results}")


if __name__ == "__main__":
    demonstrate_basic_callbacks()
