import subprocess
import os
import sys
from src.generator import generate_test_cases

# Add project root to sys.path so imports like "from src.calculator import ..." work
sys.path.insert(0, os.path.abspath("."))


def run_all(src_dir="src"):
    """
    Generate pytest tests for all Python files in src_dir and run coverage.
    """
    # Find Python files to generate tests for
    python_files = [
        f for f in os.listdir(src_dir)
        if f.endswith(".py") and f not in ("__init__.py", "generator.py")
    ]

    if not python_files:
        print(f"No Python source files found in {src_dir}.")
        return

    test_files = []

    # Generate test cases for each source file
    for file in python_files:
        module_name = f"{src_dir}.{file[:-3]}"
        with open(os.path.join(src_dir, file), "r", encoding="utf-8") as f:
            function_code = f.read()

        test_file = generate_test_cases(function_code, module_name)
        if test_file:
            test_files.append(test_file)

    # Run pytest with coverage if any tests were generated
    if test_files:
        print("Running pytest with coverage...")
        subprocess.run([
            "pytest",
            f"--cov={src_dir}",
            "--cov-report=term-missing",
            "--cov-report=html",
            *test_files
        ])
        print("Coverage report generated in htmlcov/index.html")
    else:
        print("No test files generated. Skipping pytest.")


if __name__ == "__main__":
    run_all()
