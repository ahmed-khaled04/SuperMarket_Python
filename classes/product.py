from utils import IDGenerator
class Product:
    def __init__(self , name , price , quantity , category):
        self.id = IDGenerator.generate_id("prod")
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category
    def update_stock(self , added):
        self.quantity += added
    def is_available(self , amount=1):
        return self.quantity >= amount
    def __str__(self):
        return (
            f"Product ID: {self.id}\n"
            f"Name: {self.name}\n"
            f"Price: {self.price}\n"
            f"Quantity: {self.quantity}\n"
            f"Category: {self.category}"
        )
    