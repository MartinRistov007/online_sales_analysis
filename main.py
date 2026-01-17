import random
from product import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()
p1 = Product("Laptop", 1200, 5)
p2 = Product("Mouse", 20, 50)
manager.add_product(Product("Laptop", 1200, 5))
manager.add_product(Product("Miš", 25, 10))
manager.add_product(Product("Tastatura", 45, 8))
manager.add_product(Product("Monitor", 250, 4))
manager.add_product(Product("Slušalice", 60, 15))

kupac_korpa = Cart()

if len(manager.products) >= 3:
    slucajni_proizvodi = random.sample(manager.products, 3)
    for prozvodi in slucajni_proizvodi:
        kupac_korpa.add_to_cart(prozvodi)

print("-" * 20)
kupac_korpa.display_cart()
print(f"Ukupna vrednost korpe: ${kupac_korpa.calculate_total()}")
print("-" * 20)
