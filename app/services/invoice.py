class InvoiceBuilder:
    def __init__(self, company="Lab8 Shop LLC"):
        self.company = company

    def build(self, order, net, tax):
        lines = [f"{self.company} - invoice #{order.order_id}"]
        for item in order.items:
            lines.append(f"{item.product.name} x{item.quantity} = {item.line_total():.2f}")
        lines.append(f"Net: {net:.2f}  Tax: {tax:.2f}  Total: {net + tax:.2f}")
        return "\n".join(lines)
