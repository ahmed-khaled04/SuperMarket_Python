class Cart:
    def __init__(self):
        self.items = []
    def add_item(self , item):
        self.items.append(item)
    def remove_item(self,item_name):
        for item in self.items:
            if getattr(item, 'name', str(item)) == item_name:
                self.items.remove(item)
                return True
        return False
    def clear(self):
        self.items.clear()
    def calculate_total(self):
        return sum(item.price for item in self.items)
    def __str__(self):
        if not self.items:
            return "Cart is empty."
        item_counts = {}
        for item in self.items:
            name = getattr(item, 'name', str(item))
            item_counts[name] = item_counts.get(name, 0) + 1
        items_str = "\n".join([f"{name} x{count}" for name, count in item_counts.items()])
        total = self.calculate_total()
        return f"Items in Cart:\n{items_str}\nTotal: {total}"
