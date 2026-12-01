import unittest
from name_test import get_formatted_name

class NamesTestCase(unittest.TestCase):
    """Test for the name_test.py"""

    def test_first_last_name(self):
        """Do name like naser manyunja work?"""
        formatted_name = get_formatted_name('naser', 'manyunja')
        self.assertEqual(formatted_name, 'Naser Manyunja')

    def test_first_middle_last_name(self):
        """Do names like joanis david doplin work?"""
        formatted_name = get_formatted_name('joanis', 'david', 'doplin')
        self.assertEqual(formatted_name, 'Joanis Doplin David')


unittest.main()