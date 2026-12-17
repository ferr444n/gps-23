""" tests de les funcions de transform"""
import unittest
import transform


class TestStringMethods(unittest.TestCase):
    """ tests de les transformacions de strings"""

    def test_is_upper(self):
        """ comprova to_upper_case"""
        sting = transform.to_upper_case("hello")
        self.assertEqual(sting, "HELLO")

    def test_is_lower(self):
        """ comprova to_lower_case"""
        sting = transform.to_lower_case("HELLO")
        self.assertEqual(sting, "hello")

    def test_is_capitalize(self):
        """ comprova to_capitalize"""
        sting = transform.to_capitalize("HELLO")
        self.assertEqual(sting, "Hello")


if __name__ == '__main__':
    unittest.main()
