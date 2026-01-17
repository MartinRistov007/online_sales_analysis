class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def display_all_products(self):
        for p in self.products:
            p.display_info()

    def total_inventory_value(self):
        total = sum(p.price * p.quantity for p in self.products)
        return total

    def remove_product(self, name):
        self.products = [p for p in self.products if p.name != name]
