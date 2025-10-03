class Inventory:
    def __init__(self):
        self.products = {}
    def add_product(self , product):
        if product.id not in self.products:
            self.products[product.id] = product
    def remove_product(self , product_id):
        if product_id in self.products:
            del self.products[product_id]
    def list_products(self):
        if not self.products:
            print("No products in inventory.")
            return
        print("Product List:")
        print("-" * 50)
        for product in self.products.values():
            print(
                f"ID: {product.id} | Name: {getattr(product, 'name', 'N/A')} | "
                f"Price: {getattr(product, 'price', 'N/A')} | "
                f"Quantity: {getattr(product, 'quantity', 'N/A')}"
            )
        print("-" * 50)
    def get_product(self , product_id):
        return self.products.get(product_id)
    def check_availability(self , product_id , amount=1):
        product = self.get_product(product_id)
        return product and product.is_available(amount)
    