class TaxService:
    """New business rule: the tax rate now depends on the delivery region."""

    REGION_RATES = {"kyiv": 0.2, "lviv": 0.2, "odesa": 0.18, "chernivtsi": 0.18}

    def __init__(self, rate=0.2):
        self.rate = rate

    def calculate_tax(self, amount, region):
        return round(amount * self.REGION_RATES.get(region, self.rate), 2)
