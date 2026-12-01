import unittest
from emp_file import Employee

class TestEmployeeFile(unittest.TestCase):
    """Testing whether a default and custom raise work."""

    def setUp(self):
        # Create one Employee instance with actual values for all tests
        self.my_employee = Employee("Eddy", "Derrick", 5000)

    def test_give_default_raise(self):
        # Apply the default $5,000 raise
        self.my_employee.give_raise()
        # Verify the salary increased from 50,000 to 55,000
        self.assertEqual(self.my_employee.annual, 10000)

    def test_give_custom_raise(self):
        self.my_employee.give_raise(annual=6000)
        self.assertEqual(self.my_employee.annual, 11000)
unittest.main()