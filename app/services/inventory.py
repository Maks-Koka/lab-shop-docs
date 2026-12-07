class InventoryService:
    def __init__(self, stock=None):
        self.stock = stock or {"SKU-1": 100, "SKU-2": 100, "SKU-3": 100}

    def reserve(self, items):
        for item in items:
            self.stock[item.product.sku] = self.stock.get(item.product.sku, 0) - item.quantity

    def release(self, items):
        for item in items:
            self.stock[item.product.sku] = self.stock.get(item.product.sku, 0) + item.quantity
