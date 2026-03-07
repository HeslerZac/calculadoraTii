import unittest
from calculadora import suma, resta

class TestCalculadora(unittest.TestCase):
    def test_suma(self):
        self.assertEqual(suma(7, 3), 10)
        self.assertEqual(suma(-1, 1), 0)

    
    def test_resta(self):
        self.assertEqual(resta(10, 5), 5)
        self.assertEqual(resta(0, 5), -5)

if __name__ == "__main__":
    unittest.main()