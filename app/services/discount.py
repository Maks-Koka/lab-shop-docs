class DiscountService:
    def __init__(self, codes=None):
        self.codes = codes or {"WELCOME10": 10, "VIP20": 20}

    def apply(self, amount, code):
        percent = self.codes.get(code, 0)
        return round(amount - amount * percent / 100, 2)
