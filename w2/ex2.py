import numpy as np
import random

class InventoryAnalyzer:
    def __init__(self, n = 15):
        np.random.seed(42)
        random.seed(42)

        self.quantities = np.random.randint(0, 51, n)
        self.prices = np.random.randint(5, 101, n)

    def get_low_stock_products(self):
        indexIn = np.where(self.quantities< 10)[0]
        return indexIn
    
    def get_out_of_stock_products(self):
        outindex = np.where(self.quantities == 0)[0]
        return outindex

    def get_total_value(self):
        return np.sum(self.quantities * self.prices)
    
    def get_most_valuable_product(self):
        values = self.prices * self.quantities
        max_val = np.max(values)
        maxindex = np.argmax(values)
        return maxindex, max_val
    
    def restock_low_items(self, amount = 20):
        lowindex = self.get_low_stock_products()
        self.quantities[lowindex] += amount
    
    def run(self):
        print(f"Quantities: {self.quantities}\n")
        print(f"Prices : {self.prices}\n")

        lowstock = self.get_low_stock_products()
        print(f"Low-stock products: {lowstock}\n")

        outstock = self.get_out_of_stock_products()
        print(f"Out-of-stock products: {outstock}\n")

        totalvalue = self.get_total_value()
        print(f"Total inventory value: {totalvalue}\n")

        mostvalue = self.get_most_valuable_product()
        print(f"Most valuable product: {mostvalue}\n")
        
        self.restock_low_items()
        print(f"Quantities after restocking: {self.quantities}\n")

Inventory = InventoryAnalyzer(15)
Inventory.run()