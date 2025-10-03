from utils import IDGenerator
class Order:
    def __init__(self,customer,items,status,total):
        self.id = IDGenerator.generate_id("ord")
        self.customer = customer
        self.items = items
        self.status = status
        self.total = total
    def mark_paid(self):
        self.status = "Paid"
    def __str__(self):
        items_str = '\n'.join([item.__str__() for item in self.items])
        return (
            f"Order ID: {self.id}\n"
            f"Customer: {self.customer.__str__()}\n"
            f"Items: {items_str}\n"
            f"Status: {self.status}\n"
            f"Total: {self.total}"
        )