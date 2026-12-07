class CurrencyConverter:
    def __init__(self, rates=None):
        self.rates = rates or {"UAH": 1.0, "USD": 0.024, "EUR": 0.022}

    def convert(self, amount, currency):
        return round(amount * self.rates.get(currency, 1.0), 2)
