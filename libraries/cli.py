"""
Command Line Interface for Robot Framework Web Testing
"""

import argparse
import os
import sys
import subprocess
from pathlib import Path
import yaml


def load_config(config_path: str = "config/settings.yaml"):
    """Load configuration from YAML file."""
    try:
        with open(config_path, 'r') as f:
            return yaml.safe_load(f)
    except Exception as e:
        print(f"Warning: Failed to load config from {config_path}: {e}")
        return {}


def run_tests(args):
    """Run Robot Framework tests with modern configurations."""
    config = load_config(args.config)
    
    # Build robot command
    cmd = ["robot"]
    
    # Add output directory
    output_dir = args.output or config.get('reporting', {}).get('output_dir', './reports')
    cmd.extend(["--outputdir", output_dir])
    
    # Add log level
    log_level = args.loglevel or config.get('reporting', {}).get('log_level', 'INFO')
    cmd.extend(["--loglevel", log_level])
    
    # Add browser configuration
    if args.browser:
        cmd.extend(["--variable", f"BROWSER:{args.browser}"])
    
    # Add environment configuration
    if args.env:
        env_config = config.get('environments', {}).get(args.env, {})
        for key, value in env_config.items():
            cmd.extend(["--variable", f"{key.upper()}:{value}"])
    
    # Add parallel execution
    if args.parallel:
        processes = args.processes or config.get('parallel', {}).get('processes', 4)
        cmd = ["pabot", "--processes", str(processes)] + cmd[1:]
    
    # Add test tags
    if args.include:
        cmd.extend(["--include", args.include])
    
    if args.exclude:
        cmd.extend(["--exclude", args.exclude])
    
    # Add test suite/directory
    test_path = args.tests or "tests/"
    cmd.append(test_path)
    
    print(f"Running command: {' '.join(cmd)}")
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    # Run the command
    result = subprocess.run(cmd, cwd=Path.cwd())
    return result.returncode


def setup_project():
    """Set up a new Robot Framework Web project."""
    print("Setting up Robot Framework Web project...")
    
    # Create directory structure
    directories = [
        "tests/web",
        "tests/api", 
        "tests/integration",
        "resources/keywords",
        "resources/variables",
        "libraries",
        "pages",
        "config",
        "reports",
        "drivers"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"Created directory: {directory}")
    
    # Create example files
    create_example_files()
    print("Project setup complete!")


def create_example_files():
    """Create example test files and configurations."""
    # Example web test
    web_test = """*** Settings ***
Library    ../libraries/WebLibrary.py
Suite Setup    Open Browser With Config    ${BASE_URL}    ${BROWSER}
Suite Teardown    Close Browser

*** Variables ***
${BASE_URL}    http://localhost:3000
${BROWSER}     chrome

*** Test Cases ***
Example Web Test
    [Documentation]    Example web test case
    Wait For Element Visible    id:main-content
    Wait And Click Element    id:login-button
    Wait And Input Text    id:username    testuser
    Wait And Input Text    id:password    testpass
    Wait And Click Element    id:submit-button
"""
    
    with open("tests/web/example_web_test.robot", "w") as f:
        f.write(web_test)
    
    # Example API test
    api_test = """*** Settings ***
Library    ../libraries/APILibrary.py
Suite Setup    Set API Base URL    ${API_URL}

*** Variables ***
${API_URL}    http://localhost:3000/api

*** Test Cases ***
Example API Test
    [Documentation]    Example API test case
    Send GET Request    /users
    Verify Response Status    200
    Verify Response Contains    users
"""
    
    with open("tests/api/example_api_test.robot", "w") as f:
        f.write(api_test)


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(description="Robot Framework Web Testing CLI")
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Run tests command
    run_parser = subparsers.add_parser('run', help='Run tests')
    run_parser.add_argument('--tests', '-t', default='tests/', help='Test directory or file')
    run_parser.add_argument('--browser', '-b', help='Browser to use')
    run_parser.add_argument('--env', '-e', help='Environment to use')
    run_parser.add_argument('--output', '-o', help='Output directory')
    run_parser.add_argument('--loglevel', '-l', help='Log level')
    run_parser.add_argument('--include', '-i', help='Include tags')
    run_parser.add_argument('--exclude', '-x', help='Exclude tags')
    run_parser.add_argument('--parallel', '-p', action='store_true', help='Run tests in parallel')
    run_parser.add_argument('--processes', type=int, help='Number of parallel processes')
    run_parser.add_argument('--config', '-c', default='config/settings.yaml', help='Config file path')
    
    # Setup command
    setup_parser = subparsers.add_parser('setup', help='Setup new project')
    
    args = parser.parse_args()
    
    if args.command == 'run':
        return run_tests(args)
    elif args.command == 'setup':
        setup_project()
        return 0
    else:
        parser.print_help()
        return 1


if __name__ == '__main__':
    sys.exit(main())