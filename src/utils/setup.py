#!/usr/bin/env python3
"""
Setup utilities for LLM Tools and Callbacks project.

This module provides utilities for setting up the development environment using uv.
"""

import os
import sys
import subprocess
from pathlib import Path


def run_command(command, description):
    """Run a command and handle errors."""
    print(f"Running: {description}")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✓ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False


def setup_project():
    """Set up the project environment using uv."""
    print("Setting up LLM Tools and Callbacks project with uv...\n")
    
    # Check if we're in the right directory
    if not Path("pyproject.toml").exists():
        print("Error: pyproject.toml not found. Please run this script from the project root.")
        return False
    
    # Check if uv is installed
    if not run_command("uv --version", "Checking uv installation"):
        print("Error: uv is not installed. Please install uv first:")
        print("  curl -LsSf https://astral.sh/uv/install.sh | sh")
        return False
    
    # Install dependencies using uv
    print("\nInstalling dependencies with uv...")
    if not run_command("uv sync", "Installing project dependencies"):
        return False
    
    # Install development dependencies
    print("\nInstalling development dependencies...")
    if not run_command("uv sync --dev", "Installing development dependencies"):
        return False
    
    # Create .env file if it doesn't exist
    if not Path(".env").exists():
        print("\nCreating .env file from template...")
        if Path("env.example").exists():
            with open("env.example", "r") as f:
                env_content = f.read()
            with open(".env", "w") as f:
                f.write(env_content)
            print("✓ Created .env file from template")
            print("  Please edit .env file with your API keys")
        else:
            print("⚠ env.example not found, skipping .env creation")
    
    # Set up Jupyter kernel
    print("\nSetting up Jupyter kernel...")
    kernel_name = "llm-tools-callbacks"
    run_command("uv run python -m ipykernel install --user --name={kernel_name} --display-name='LLM Tools and Callbacks'", 
                "Installing Jupyter kernel")
    
    print("\n" + "="*50)
    print("✓ Project setup completed successfully!")
    print("\nNext steps:")
    print("1. Edit .env file with your API keys")
    print("2. Activate the uv environment:")
    print("   uv shell")
    print("3. Start Jupyter notebook:")
    print("   uv run jupyter notebook")
    print("4. Open notebooks/01_basic_tools_demo.ipynb")
    print("\nHappy coding! 🚀")
    
    return True


def run_tests():
    """Run the test suite using uv."""
    print("Running tests with uv...")
    return run_command("uv run pytest tests/ -v", "Running test suite")


def format_code():
    """Format code using black via uv."""
    print("Formatting code with uv...")
    return run_command("uv run black src/ tests/", "Formatting code with black")


def lint_code():
    """Lint code using flake8 via uv."""
    print("Linting code with uv...")
    return run_command("uv run flake8 src/ tests/", "Linting code with flake8")


def install_dev_deps():
    """Install development dependencies."""
    print("Installing development dependencies with uv...")
    return run_command("uv sync --dev", "Installing development dependencies")


def update_deps():
    """Update dependencies."""
    print("Updating dependencies with uv...")
    return run_command("uv lock --upgrade", "Updating dependencies")


def main():
    """Main function."""
    if len(sys.argv) < 2:
        print("Usage: uv run python -m src.utils.setup [setup|test|format|lint|dev|update]")
        print("\nCommands:")
        print("  setup   - Set up the project environment")
        print("  test    - Run the test suite")
        print("  format  - Format code with black")
        print("  lint    - Lint code with flake8")
        print("  dev     - Install development dependencies")
        print("  update  - Update dependencies")
        return
    
    command = sys.argv[1].lower()
    
    if command == "setup":
        setup_project()
    elif command == "test":
        run_tests()
    elif command == "format":
        format_code()
    elif command == "lint":
        lint_code()
    elif command == "dev":
        install_dev_deps()
    elif command == "update":
        update_deps()
    else:
        print(f"Unknown command: {command}")
        print("Available commands: setup, test, format, lint, dev, update")


if __name__ == "__main__":
    main()
