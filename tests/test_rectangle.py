import unittest
import rectangle


class RectangleTestCase(unittest.TestCase):
    def test_zero_area(self):
        self.assertEqual(rectangle.area(5, 0), 0)

    def test_zero_perimeter(self):
        self.assertEqual(rectangle.perimeter(0, 0), 0)

    def test_perimeter_one_zero(self):
        self.assertEqual(rectangle.perimeter(5, 0), 10)

    def test_neg_area(self):
        with self.assertRaises(ValueError):
            rectangle.area(-3, 5)

    def test_neg_perimeter(self):
        with self.assertRaises(ValueError):
            rectangle.perimeter(5, -7)

    def test_area(self):
        self.assertEqual(rectangle.area(5, 10), 50)

    def test_area_fractional(self):
        self.assertAlmostEqual(rectangle.area(2.3, 1.7), 3.91)

    def test_perimeter(self):
        self.assertEqual(rectangle.perimeter(5, 10), 30)

    def test_perimeter_fractional(self):
        self.assertAlmostEqual(rectangle.perimeter(2.3, 1.1), 6.8)
