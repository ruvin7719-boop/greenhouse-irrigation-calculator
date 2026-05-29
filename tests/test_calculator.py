import unittest

from calculator import calculate_irrigation
from validator import validate_inputs


class TestCalculator(unittest.TestCase):

    def test_normal_case(self):
        result, _ = calculate_irrigation(
            "Томаты",
            10,
            25,
            60
        )

        self.assertTrue(result > 0)

    def test_zero_area(self):
        with self.assertRaises(ValueError):
            validate_inputs(0, 20, 50)

    def test_negative_area(self):
        with self.assertRaises(ValueError):
            validate_inputs(-5, 20, 50)

    def test_invalid_humidity_high(self):
        with self.assertRaises(ValueError):
            validate_inputs(10, 20, 150)

    def test_invalid_humidity_low(self):
        with self.assertRaises(ValueError):
            validate_inputs(10, 20, -5)

    def test_invalid_temperature(self):
        with self.assertRaises(ValueError):
            validate_inputs(10, -100, 50)


if __name__ == "__main__":
    unittest.main()