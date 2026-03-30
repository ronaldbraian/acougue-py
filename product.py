# product.py

class Product:
    def __init__(self, name, price_kg, stock_kg):
        self.name = name
        self.price_kg = price_kg
        self.stock_kg = stock_kg

    def sell(self, quantity):
        if quantity <= self.stock_kg:
            self.stock_kg -= quantity
            total = quantity * self.price_kg
            return total
        else:
            return "Estoque insuficiente"


class Meat(Product):
    def __init__(self, name, price_kg, stock_kg, animal_type):
        super().__init__(name, price_kg, stock_kg)
        self.animal_type = animal_type