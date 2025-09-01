"""
Unit tests for LLM Tools demonstrating testing patterns.

These tests show how to test LLM Tools similar to testing callbacks.
"""

import pytest
import sys
import os

# Add src to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from tools.basic_tools import CalculatorTool, WeatherTool, SearchTool


class TestCalculatorTool:
    """Test cases for CalculatorTool."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.calculator = CalculatorTool()
    
    def test_addition(self):
        """Test addition operation."""
        result = self.calculator.execute("add", 5, 3)
        assert result["success"] is True
        assert result["result"] == 8
        assert result["operation"] == "add"
    
    def test_subtraction(self):
        """Test subtraction operation."""
        result = self.calculator.execute("subtract", 10, 4)
        assert result["success"] is True
        assert result["result"] == 6
        assert result["operation"] == "subtract"
    
    def test_multiplication(self):
        """Test multiplication operation."""
        result = self.calculator.execute("multiply", 6, 7)
        assert result["success"] is True
        assert result["result"] == 42
        assert result["operation"] == "multiply"
    
    def test_division(self):
        """Test division operation."""
        result = self.calculator.execute("divide", 15, 3)
        assert result["success"] is True
        assert result["result"] == 5
        assert result["operation"] == "divide"
    
    def test_division_by_zero(self):
        """Test division by zero error handling."""
        result = self.calculator.execute("divide", 10, 0)
        assert result["success"] is False
        assert "Division by zero" in result["error"]
    
    def test_unknown_operation(self):
        """Test unknown operation error handling."""
        result = self.calculator.execute("power", 2, 3)
        assert result["success"] is False
        assert "Unknown operation" in result["error"]


class TestWeatherTool:
    """Test cases for WeatherTool."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.weather = WeatherTool()
    
    def test_weather_lookup(self):
        """Test weather lookup functionality."""
        result = self.weather.execute("New York")
        assert result["success"] is True
        assert "data" in result
        assert result["data"]["location"] == "New York"
        assert "temperature" in result["data"]
        assert "condition" in result["data"]
    
    def test_weather_data_structure(self):
        """Test weather data structure."""
        result = self.weather.execute("London")
        data = result["data"]
        
        required_fields = ["location", "temperature", "condition", "humidity", "wind_speed"]
        for field in required_fields:
            assert field in data


class TestSearchTool:
    """Test cases for SearchTool."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.search = SearchTool()
    
    def test_search_functionality(self):
        """Test search functionality."""
        result = self.search.execute("machine learning")
        assert result["success"] is True
        assert "results" in result
        assert "total_results" in result
        assert result["query"] == "machine learning"
    
    def test_search_max_results(self):
        """Test search with max_results parameter."""
        result = self.search.execute("python", max_results=3)
        assert result["success"] is True
        assert len(result["results"]) <= 3
    
    def test_search_results_structure(self):
        """Test search results structure."""
        result = self.search.execute("artificial intelligence")
        results = result["results"]
        
        if results:  # If we have results
            first_result = results[0]
            required_fields = ["title", "snippet", "url"]
            for field in required_fields:
                assert field in first_result


class TestToolIntegration:
    """Integration tests for tool usage patterns."""
    
    def test_tool_registration(self):
        """Test tool registration pattern (similar to callback registration)."""
        tools = {
            "calculator": CalculatorTool(),
            "weather": WeatherTool(),
            "search": SearchTool()
        }
        
        assert "calculator" in tools
        assert "weather" in tools
        assert "search" in tools
        
        # Test that tools can be accessed by name
        calc_result = tools["calculator"].execute("add", 2, 3)
        assert calc_result["result"] == 5
    
    def test_tool_execution_pattern(self):
        """Test tool execution pattern (similar to callback execution)."""
        def execute_tool(tool_name: str, tool_dict: dict, *args, **kwargs):
            """Execute a tool by name - similar to callback execution."""
            if tool_name in tool_dict:
                return tool_dict[tool_name].execute(*args, **kwargs)
            else:
                return {"success": False, "error": f"Tool {tool_name} not found"}
        
        tools = {
            "calculator": CalculatorTool(),
            "weather": WeatherTool()
        }
        
        # Test successful execution
        result = execute_tool("calculator", tools, "add", 5, 3)
        assert result["success"] is True
        assert result["result"] == 8
        
        # Test tool not found
        result = execute_tool("nonexistent", tools, "test")
        assert result["success"] is False
        assert "not found" in result["error"]


if __name__ == "__main__":
    pytest.main([__file__])
