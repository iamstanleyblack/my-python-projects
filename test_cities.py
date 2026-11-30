import unittest
from city_functions import city_country

class NameTestCase(unittest.TestCase):
    """Testing the names"""
    def test_cities_country(self):
        formatted_name = city_country('nairobi', 'kenya', 40000)
        self.assertEqual(formatted_name, 'Nairobi, Kenya - Population 40000')

unittest.main()