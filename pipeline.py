'''
Amir Tabatabaei
Student#: 059-059-048
Date: 2026-12-12
PRO675V1Q

Final Exam
'''

"""Simulated CI pipeline that runs linting and unit tests on a Python script."""

import sys
import linter
import test_rectangle


def run_pipeline(script_path):
    """Execute the full linting + unit testing pipeline on script_path."""
    print("=" * 65)
    print(f"PIPELINE EXECUTION REPORT FOR: {script_path}")
    print("=" * 65)

    # Stage 1: Linting and Syntactic Analysis
    print("\n[Stage 1] Linting & Syntactic Analysis")
    print("-" * 65)
    lint_passed = linter.lint_script(script_path)

    # Stage 2: Unit Testing
    print("\n[Stage 2] Unit Testing")
    print("-" * 65)
    tests_passed, test_report = test_rectangle.run_unit_tests(script_path)
    print(test_report["details"].rstrip())
    print(
        f"STATUS: {'PASSED' if tests_passed else 'FAILED'} "
        f"(Ran {test_report['tests_run']} test(s), "
        f"Failures: {test_report['failures']}, Errors: {test_report['errors']})"
    )

    # Overall Pipeline Summary
    overall_passed = lint_passed and tests_passed
    print("\n" + "=" * 65)
    if overall_passed:
        print("OVERALL PIPELINE RESULT: PASSED - Code passed linting and all unit tests!")
    else:
        print("OVERALL PIPELINE RESULT: FAILED - Please review the issues above.")
    print("=" * 65)

    return overall_passed


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "rectangle.py"
    success = run_pipeline(target)
    sys.exit(0 if success else 1)
