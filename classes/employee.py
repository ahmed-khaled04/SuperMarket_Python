from utils import IDGenerator
from .payment import Payment
from .reciept import Reciept
class Employee:
    def __init__(self , name , role = "Cashier"):
        self.name = name
        self.role = role
        self.id = IDGenerator.generate_id("emp")
    def process_order(self , order):
        print("=================")
        print("1.Cash")
        print("2.Credit")
        pay_method = int(input("Enter Mehtod Of Payment:"))
        if pay_method == 1:
            pay_method = "Cash"
        elif pay_method == 2:
            pay_method = "Credit Card"
        pay =  Payment(pay_method, order.total ,"Pending")
        print(f"Payment Status Is {pay.status}")
        pay.process()
        print(f"Payment Status Is {pay.status}")
        order.mark_paid()
        rec = Reciept(order,pay)
        rec.print_reciept()
    def __str__(self):
        return f"Employee ID: {self.id}\nName: {self.name}\nRole: {self.role}"