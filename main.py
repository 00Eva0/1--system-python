from logs import Logs
from price_list import PriceList
from managment import ManagmentCenter
from products.remove_products import remove_products
from products.products import ProductCotolog
# from gui.manadgment import managment
# from gui.move_products import movment
# import tkinter as tk

# главные сущьности
logger = Logs()
hmao = ManagmentCenter("ХМАО Югра", logger)
# cоздание продуктов
product = ProductCotolog(logger)
catalog = product.products


hmao.create_store("пятёрочка", 2, catalog, PriceList)
hmao.create_store("шестёрочка", 20, catalog, PriceList)


hmao.create_product((1, "Молоко", "4%", "0.95л", "Простоквашино"), 100, product)
hmao.create_product((2, "Кефир", "2.5%", "0.93л", "Простоквашино"), 95, product)
hmao.create_product((3, "Сметана", "20%", "0.3кг", "Домик в деревне"), 130, product)
hmao.create_product((4, "Творог", "9%", "0.2кг", "Савушкин продукт"), 110, product)
hmao.create_product((5, "Масло сливочное", "82.5%", "0.18кг", "Брест-Литовск"), 190, product)
hmao.create_product((6, "Йогурт", "2.5%", "0.11кг", "Чудо"), 45, product)
hmao.create_product((7, "Сыр Гауда", "45%", "0.2кг", "Ламбер"), 240, product)
hmao.create_product((8, "Ряженка", "3.2%", "0.45л", "Большая кружка"), 85, product)
hmao.create_product((9, "Сливки", "10%", "0.2л", "Петмол"), 90, product)
hmao.create_product((10, "Молоко сгущенное", "8.5%", "0.38кг", "Алексеевское"), 150, product)
hmao.create_product((11, "Майонез Провансаль", "67%", "0.4кг", "Слобода"), 120, product)
hmao.create_product((12, "Кефир", "1%", "1л", "ВкусВилл"), 90, product)
hmao.create_product((13, "Сметана", "15%", "0.35кг", "Простоквашино"), 115, product)
hmao.create_product((14, "Творог зерненый", "5%", "0.35кг", "Савушкин продукт"), 140, product)
hmao.create_product((15, "Масло подсолнечное", "100%", "0.9л", "Олейна"), 135, product)
hmao.create_product((16, "Сыр Тильзитер", "45%", "0.15кг", "Брест-Литовск"), 180, product)

# managment(hmao, product, catalog, PriceList)
# movment(hmao)