# stock.py

class Stock:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def list_products(self):
        for product in self.products:
            print(f"{product.name} - {product.animal_type} - "
                  f"R${product.price_kg}/kg - Estoque: {product.stock_kg}kg")

    def sell_product(self, name, quantity):
        for product in self.products:
            if product.name.lower() == name.lower():
                return product.sell(quantity)

        return "Produto não encontrado"