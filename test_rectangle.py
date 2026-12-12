'''
Amir Tabatabaei
Student#: 059-059-048
Date: 2026-12-12
PRO675V1Q

Final Exam
'''


"""Unit test module for validating the pipeline-passed rectangle script."""

import importlib.util
import io
import random
import unittest


def load_target_module(script_path):
    """Dynamically load a Python script from a file path."""

    spec = importlib.util.spec_from_file_location("target_module", script_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load Python script from '{script_path}'.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    return module


def build_test_suite(target_module):
    """Build a unittest.TestCase class bound to the dynamically loaded module."""

    class TestCalculateArea(unittest.TestCase):
        """Unit tests for calculate_area(width, height)."""

        def test_negative_values_error_message(self):
            """Passing negative dimensions must raise ValueError with the expected message."""

            expected_msg = "Width and height must be non-negative."

            for width, height in [(-1, -2), (-5, 4), (3, -7)]:
                with self.subTest(width=width, height=height):
                    with self.assertRaises(ValueError) as context:
                        target_module.calculate_area(width, height)
                    self.assertEqual(str(context.exception), expected_msg)

        def test_known_positive_values(self):
            """Verify exact area output for known positive parameters such as (3, 4)."""

            self.assertEqual(target_module.calculate_area(3, 4), 12)
            self.assertEqual(target_module.calculate_area(0, 10), 0)
            self.assertAlmostEqual(target_module.calculate_area(2.5, 4.0), 10.0)

        def test_random_runtime_values(self):
            """Verify area calculation using randomly generated widths and heights at runtime."""

            for _ in range(10):
                width = round(random.uniform(0.1, 100.0), 2)
                height = round(random.uniform(0.1, 100.0), 2)
                expected_area = width * height

                with self.subTest(width=width, height=height):
                    actual_area = target_module.calculate_area(width, height)
                    self.assertAlmostEqual(actual_area, expected_area, places=6)

    loader = unittest.TestLoader()
    return loader.loadTestsFromTestCase(TestCalculateArea)


def run_unit_tests(script_path):
    """Load the target script, execute all unit tests, and return results."""

    target_module = load_target_module(script_path)
    suite = build_test_suite(target_module)

    stream = io.StringIO()
    runner = unittest.TextTestRunner(stream=stream, verbosity=2)
    result = runner.run(suite)

    report = {
        "passed": result.wasSuccessful(),
        "tests_run": result.testsRun,
        "failures": len(result.failures),
        "errors": len(result.errors),
        "details": stream.getvalue(),
    }
    
    return result.wasSuccessful(), report
