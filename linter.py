"""
Amir Tabatabaei
Student#: 059-059-048
Date: 2026-12-12
PRO675V1Q

Final Exam
"""

import ast
import os
import pycodestyle


def lint_script(file_path):
    """Check a Python file for syntax errors and PEP8 style violations."""
    if not os.path.isfile(file_path):
        print(f"Error: File '{file_path}' not found.")
        return False

    # Syntactic analysis
    try:
        with open(file_path, mode="r", encoding="utf-8") as file:
            ast.parse(file.read(), filename=file_path)
    except SyntaxError as exc:
        print(f"FAIL: SyntaxError at Line {exc.lineno}, Col {exc.offset}: {exc.msg}")
        return False

    # PEP8 style linting using pycodestyle
    print(f"Checking PEP8 style for: {file_path}\n")
    style = pycodestyle.StyleGuide(
        format="Line %(row)d, Col %(col)d [%(code)s]: %(text)s"
    )
    result = style.check_files([file_path])

    if result.total_errors == 0:
        print("PASS: No syntax or PEP8 style violations found!")
        return True

    print(f"\nFAIL: Found {result.total_errors} PEP8 violation(s).")
    return False
