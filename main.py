#main.py
from product import Meat
from stock import Stock

stock = Stock()

# Criando carnes
p1 = Meat("Picanha", 79.0, 100, "Bovino")
p2 = Meat("Ponta de Peito", 29.0, 100, "Bovino")
p3 = Meat("Acém", 37.0, 100, "Bovino")
p4 = Meat("Fraldinha", 49.0, 100, "Bovino")
p5 = Meat("Setinho", 39.0, 100, "Bovino")
p6 = Meat("Contra Filé", 39.0, 100, "Bovino")
p7 = Meat("Filé Mignon", 49.0, 100, "Bovino")
p8 = Meat("Costela Dianteira", 36.0, 100, "Bovino")
p9 = Meat("Costela Ripa", 29.0, 100, "Bovino")
p10 = Meat("Costela Ponta", 28.0, 100, "Bovino")
p11 = Meat("Contra Filé s/ Osso", 59.0, 100, "Bovino")
p12 = Meat("Alcatra", 59.0, 100, "Bovino")
p13 = Meat("Mignon", 69.0, 100, "Bovino")

meats = [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12, p13]
stock.list_products()