from store import Store
from warehouse import Warehouse
class ManagmentCenter:
    def __init__(self, name, logger):
        self.name = name
        self.stores = dict()
        self.price_list = dict()
        self.logger = logger

    def create_store(self, name, region_coef, catalog, PriceList):
        warehouse = Warehouse(f"склад магазина {name}", self.logger, catalog)
        price_list = PriceList(region_coef, self.logger)
        self.stores[name] = (Store(name, warehouse, price_list, self.logger, catalog))

    def create_product(self, new_product, price, product):
        product.register(new_product[0], new_product[1], new_product[2], new_product[3], new_product[4])
        self.price_list[new_product[0]] = price
        for store in self.stores.values():
            store.price_list.refrash(self.price_list) 
            store.warehouse.add_product(new_product[0], 0)
