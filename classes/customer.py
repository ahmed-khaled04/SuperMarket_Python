from utils import IDGenerator
from .order import Order
class Customer:
    def __init__(self , name , cart):
        self.id = IDGenerator.generate_id("cust")
        self.name = name
        self.cart = cart
    def add_to_cart(self , product , quantity):
        for i in range(quantity):
            self.cart.add_item(product)
    def remove_from_cart(self,product,quantity):
        removed = 0
        for _ in range(quantity):
            if self.cart.remove_item(product.name):
                removed += 1
            else:
                print(f"Error: {product.name} not found in cart.")
                break
        if removed:
            print(f"Removed {removed} x {product.name} from cart.")
        else:
            print(f"No {product.name} removed from cart.")
    
    def checkout(self , employee):
        ord = Order(self,self.cart.items ,"Pending",self.cart.calculate_total())
        print(f"Order Status Is {ord.status}")
        employee.process_order(ord)
        print(f"Order Status Is {ord.status}")
        def __str__(self):
            return f"Customer ID: {self.id}\nName: {self.name}"


