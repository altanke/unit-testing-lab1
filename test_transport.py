import unittest
from transport import calculate_fare

class TestTransportFare(unittest.TestCase):
    def test_zone_1_adult(self):
        self.assertEqual(calculate_fare(1, 'adult'), 100)

    def test_zone_2_adult(self):
        self.assertEqual(calculate_fare(2, 'adult'), 200)

    def test_zone_3_adult(self):
        self.assertEqual(calculate_fare(3, 'adult'), 300)

    def test_zone_1_child(self):
        self.assertEqual(calculate_fare(1, 'child'), 50.0)

    def test_zone_2_child(self):
        self.assertEqual(calculate_fare(2, 'child'), 100.0)

    def test_zone_3_child(self):
        self.assertEqual(calculate_fare(3, 'child'), 150.0)

    def test_invalid_zone(self):
        with self.assertRaises(ValueError):
            calculate_fare(0, 'adult')
        with self.assertRaises(ValueError):
            calculate_fare(4, 'adult')

    def test_invalid_ticket_type(self):
        with self.assertRaises(ValueError):
            calculate_fare(1, 'student')
        with self.assertRaises(ValueError):
            calculate_fare(1, '')

if __name__ == '__main__':
    unittest.main()