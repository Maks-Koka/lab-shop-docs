class EventLogger:
    def __init__(self):
        self.lines = []

    def log(self, message):
        self.lines.append(message)


class AuditTrail:
    def __init__(self):
        self.records = []

    def record(self, event, order_id, amount):
        self.records.append({"event": event, "order_id": order_id, "amount": amount})
