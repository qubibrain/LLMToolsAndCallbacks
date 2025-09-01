#!/usr/bin/env python3
"""
Setup script for LLM Tools and Callbacks project.

This script helps set up the development environment and install dependencies.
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
    """Set up the project environment."""
    print("Setting up LLM Tools and Callbacks project...\n")
    
    # Check if we're in the right directory
    if not Path("requirements.txt").exists():
        print("Error: requirements.txt not found. Please run this script from the project root.")
        return False
    
    # Create virtual environment
    if not Path("venv").exists():
        print("Creating virtual environment...")
        if not run_command("python3 -m venv venv", "Creating virtual environment"):
            return False
    
    # Determine activation command based on OS
    if sys.platform == "win32":
        activate_cmd = "venv\\Scripts\\activate"
        pip_cmd = "venv\\Scripts\\pip"
    else:
        activate_cmd = "source venv/bin/activate"
        pip_cmd = "venv/bin/pip"
    
    # Install dependencies
    print("\nInstalling dependencies...")
    if not run_command(f"{pip_cmd} install --upgrade pip", "Upgrading pip"):
        return False
    
    if not run_command(f"{pip_cmd} install -r requirements.txt", "Installing project dependencies"):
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
    
    # Install development dependencies
    print("\nInstalling development dependencies...")
    dev_deps = ["jupyter", "ipykernel", "black", "flake8"]
    for dep in dev_deps:
        run_command(f"{pip_cmd} install {dep}", f"Installing {dep}")
    
    # Set up Jupyter kernel
    print("\nSetting up Jupyter kernel...")
    kernel_name = "llm-tools-callbacks"
    run_command(f"{pip_cmd} install ipykernel", "Installing ipykernel")
    run_command(f"{pip_cmd} run python -m ipykernel install --user --name={kernel_name} --display-name='LLM Tools and Callbacks'", 
                "Installing Jupyter kernel")
    
    print("\n" + "="*50)
    print("✓ Project setup completed successfully!")
    print("\nNext steps:")
    print("1. Edit .env file with your API keys")
    print("2. Activate virtual environment:")
    if sys.platform == "win32":
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    print("3. Start Jupyter notebook:")
    print("   jupyter notebook")
    print("4. Open notebooks/01_basic_tools_demo.ipynb")
    print("\nHappy coding! 🚀")
    
    return True


def run_tests():
    """Run the test suite."""
    print("Running tests...")
    return run_command("python -m pytest tests/ -v", "Running test suite")


def format_code():
    """Format code using black."""
    print("Formatting code...")
    return run_command("black src/ tests/", "Formatting code with black")


def lint_code():
    """Lint code using flake8."""
    print("Linting code...")
    return run_command("flake8 src/ tests/", "Linting code with flake8")


def main():
    """Main function."""
    if len(sys.argv) < 2:
        print("Usage: python setup.py [setup|test|format|lint]")
        print("\nCommands:")
        print("  setup   - Set up the project environment")
        print("  test    - Run the test suite")
        print("  format  - Format code with black")
        print("  lint    - Lint code with flake8")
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
    else:
        print(f"Unknown command: {command}")
        print("Available commands: setup, test, format, lint")


if __name__ == "__main__":
    main()
