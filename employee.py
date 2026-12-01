class Employee:
    def __init__(self, first_name, last_name, annual_salary):
        self.first_name = first_name
        self.last_name = last_name
        self.annual_salary = annual_salary

    def give_raise(self, money_raised=5000):
        self.annual_salary += money_raised
        print("We currenlty have " + str(self.annual_salary))
        print("Your name is " + self.first_name + ' ' + self.last_name)
