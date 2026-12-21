import unittest
import triangle


class TriangleTestCase(unittest.TestCase):
    def test_zero_area(self):
        self.assertEqual(triangle.area(5, 0), 0)

    def test_zero_perimeter(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(0, 0, 0)

    def test_perimeter_one_zero(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(0, 5, 5)

    def test_perimeter_impossible(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(1, 2, 10)

    def test_perimeter_degenerate(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(2, 3, 5)

    def test_neg_area(self):
        with self.assertRaises(ValueError):
            triangle.area(-3, 5)

    def test_neg_perimeter(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(4, 5, -3)

    def test_area(self):
        self.assertEqual(triangle.area(10, 5), 25)

    def test_area_fractional(self):
        self.assertAlmostEqual(triangle.area(3.1, 2.2), 3.41)

    def test_perimeter(self):
        self.assertEqual(triangle.perimeter(6, 8, 10), 24)

    def test_perimeter_fractional(self):
        self.assertAlmostEqual(triangle.perimeter(2.3, 3.1, 4.2), 9.6)
