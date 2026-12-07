class ShippingCalculator:
    def __init__(self, rates=None, free_from=2000):
        self.rates = rates or {"kyiv": 50, "lviv": 70, "odesa": 75, "chernivtsi": 90}
        self.free_from = free_from

    def cost(self, region, subtotal):
        if subtotal >= self.free_from:
            return 0
        return self.rates.get(region, 150)
