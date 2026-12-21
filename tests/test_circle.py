import unittest
import circle
import math

class CircleTestCase(unittest.TestCase):
    def test_zero_area(self):
        self.assertEqual(circle.area(0), 0)

    def test_zero_perimeter(self):
        self.assertEqual(circle.perimeter(0), 0)

    def test_neg_area(self):
        with self.assertRaises(ValueError):
            circle.area(-3)

    def test_neg_perimeter(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-7)

    def test_area(self):
        self.assertAlmostEqual(circle.area(5), math.pi * 25)

    def test_area_fractional(self):
        self.assertAlmostEqual(circle.area(2.39), math.pi * 5.7121)

    def test_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(5), math.pi * 10)

    def test_perimeter_fractional(self):
        self.assertAlmostEqual(circle.perimeter(1.7), math.pi * 3.4)
