# src/generator.py
import os
import re
import requests
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_API_URL = os.getenv("GROQ_API_URL", "https://api.groq.com/openai/v1")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing in your .env file.")


def clean_groq_response(response_text: str) -> str:
    """
    Extract only the Python code from Groq response.
    Handles responses with explanations or markdown.
    """
    # Look for code between ```python ... ```
    code_match = re.search(r"```python(.*?)```", response_text, re.DOTALL)
    if code_match:
        return code_match.group(1).strip()
    # fallback: if no ```python``` block, remove any ``` markers
    return response_text.replace("```", "").strip()


def generate_test_cases(function_code: str, module_name: str) -> str:
    """
    Generate pytest test cases for a given Python function code using Groq API.
    Returns the path of the generated test file.
    """
    if not GROQ_API_KEY:
        raise ValueError("API_KEY not set in environment")

    prompt = f"""
    You are a Python developer. Generate pytest test cases for the following code.
    Use simple integer numbers only, no complex floats. 
    Include edge cases (like divide by zero) and proper exception handling.
    Only output valid Python code — do NOT include explanations.
    Code:
    {function_code}
    """

    response = requests.post(
        f"{GROQ_API_URL}/chat/completions",
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "llama-3.3-70b-versatile",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.2
        }
    )

    response.raise_for_status()
    result = response.json()
    raw_test_code = result["choices"][0]["message"]["content"]

    # Clean Groq response to extract only Python code
    test_code = clean_groq_response(raw_test_code)

    # Write to test file
    os.makedirs("tests", exist_ok=True)
    test_file_path = os.path.join("tests", f"test_{module_name.split('.')[-1]}.py")
    with open(test_file_path, "w", encoding="utf-8") as f:
        f.write(test_code)

    print(f"Generated test file: {test_file_path}")
    return test_file_path
