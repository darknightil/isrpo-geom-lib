import unittest
import square


class SquareTestCase(unittest.TestCase):
    def test_zero_area(self):
        self.assertEqual(square.area(0), 0)

    def test_zero_perimeter(self):
        self.assertEqual(square.perimeter(0), 0)

    def test_neg_area(self):
        with self.assertRaises(ValueError):
            square.area(-3)

    def test_neg_perimeter(self):
        with self.assertRaises(ValueError):
            square.perimeter(-7)

    def test_area(self):
        self.assertEqual(square.area(5), 25)

    def test_area_fractional(self):
        self.assertAlmostEqual(square.area(2.5), 6.25)

    def test_perimeter(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_perimeter_fractional(self):
        self.assertAlmostEqual(square.perimeter(1.7), 6.8)

    def test_perimeter2(self):
        self.assertEqual(square.perimeter(6), 24)
