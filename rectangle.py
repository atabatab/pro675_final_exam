'''
Amir Tabatabaei
Student#: 059-059-048
Date: 2026-12-12
PRO675V1Q

Final Exam
'''

"""Module for calculating the area of a rectangle."""


def calculate_area(width, height):
    """Return the area of a rectangle given non-negative width and height."""

    if isinstance(width, bool) or isinstance(height, bool):
        raise TypeError("Width and height must be numeric values.")
    if (
        not isinstance(width, (int, float))
        or not isinstance(height, (int, float))
    ):
        raise TypeError("Width and height must be numeric values.")
    if width < 0 or height < 0:
        raise ValueError("Width and height must be non-negative.")

    return width * height
