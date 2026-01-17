from product import Product
from product_manager import ProductManager

manager = ProductManager()
p1 = Product("Laptop", 1200, 5)
p2 = Product("Mouse", 20, 50)

manager.add_product(p1)
manager.add_product(p2)

print("Current Inventory:")
manager.display_all_products()
print(f"Total Value: {manager.total_inventory_value()}")
