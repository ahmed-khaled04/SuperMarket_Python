class Reciept:
    def __init__(self , order , payment):
        self.order = order
        self.payment = payment
    def print_reciept(self):
        print("=" * 40)
        print("         Supermarket Receipt")
        print("=" * 40)
        print(f"Order ID: {self.order.id}")
        print(f"Customer: {self.order.customer.name}")
        print("-" * 40)
        print("Items:")
        item_counts = {}
        for item in self.order.items:
            name = getattr(item, 'name', str(item))
            item_counts[name] = item_counts.get(name, 0) + 1
        for name, count in item_counts.items():
            print(f"{name} x{count}")
        print("-" * 40)
        print(f"Status: {self.order.status}")
        print(f"Total: {self.order.total}")
        print("-" * 40)
        print(self.payment.__str__())
        print("=" * 40)
        print("   Thank you for shopping with us!")
        print("=" * 40)