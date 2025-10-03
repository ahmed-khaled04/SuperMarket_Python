from utils import IDGenerator
class Payment:
    def __init__(self ,method , amount , status):
        self.id = IDGenerator.generate_id("pay")
        self.method = method
        self.amount = amount
        self.status = status
    def process(self):
        self.status = "Paid"
    def __str__(self):
        return (
            f"Payment ID: {self.id}\n"
            f"Method: {self.method}\n"
            f"Amount: {self.amount}\n"
            f"Status: {self.status}"
        )