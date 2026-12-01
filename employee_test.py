import unittest
from employee import Employee

class TestAnonymousSurvey(unittest.TestCase):
    def setUp(self):
        self.first_name = 'John'
        self.last_name = 'Doe'
        self.salary = 5000
    def test_give_default_raise(self):
        self.first_name
        self.assertIn(self.responses[0], self.my_survey.responses)
        
    
    def test_give_custom_raise(self):
    