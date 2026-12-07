class DocumentFormatter:
    """Former BaseDocument. Now a plain helper object that other classes RECEIVE, not inherit."""

    def __init__(self, currency="UAH"):
        self._currency = currency

    def money(self, amount):
        return f"{amount:.2f} {self._currency}"

    def line(self, label, amount):
        return f"{label} = {self.money(amount)}"

    def render(self, header, lines, footer):
        return "\n".join([header, *lines, footer])
