import unittest
from name_function import get_formatted_name

class NameTestCase(unittest.TestCase):
    """Tests for name_function.py"""

    def test_file_last_name(self):
        """Do names like 'Janis Joplin' work?"""
        formatted_name = get_formatted_name('stanley', 'black')
        self.assertEqual(formatted_name, 'Stanley Black')


    def test_first_last_middle_name(self):
        """Do names like 'Wolfgang Amadeus Mozart' work?"""
        formatted_name = get_formatted_name('wolfgang', 'mozart', 'amadeus')
        self.assertEqual(formatted_name, 'Wolfgang Amadeus Mozart')

unittest.main()
"""
assertEqual(a, b)   |   Verify that a == b
assertNotEqual(a, b) |  Verify that a != b
assertTrue(x)       |   Verify that x is True
assertFalse(x)      |   Verify that x is False
assertIn(item, list)|   Verify that item is in list
assertNotIn(item, list) | Verify that item is not in lis
"""