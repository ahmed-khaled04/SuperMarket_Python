from .admin import Admin
from .employee import Employee
from .customer import Customer

class Author:
    def __init__(self):
        self.accounts = {}

    def register_admin(self, name, password):
        admin = Admin(name)
        self.accounts[admin.id] = {'user': admin, 'password': password, 'role': 'admin'}
        return admin

    def register_employee(self, name, password, role):
        employee = Employee(name, role)
        self.accounts[employee.id] = {'user': employee, 'password': password, 'role': 'employee'}
        return employee

    def register_customer(self, name, password, cart):
        customer = Customer(name, cart)
        self.accounts[customer.id] = {'user': customer, 'password': password, 'role': 'customer'}
        return customer

    def login(self, name, password):
        for account in self.accounts.values():
            if account['user'].name == name and account['password'] == password:
                return account
            
        return None 
