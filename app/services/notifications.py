class EmailSender:
    def __init__(self):
        self.outbox = []

    def send(self, to, subject, body):
        self.outbox.append((to, subject, body))
        return True


class SmsSender:
    def __init__(self):
        self.outbox = []

    def send(self, phone, text):
        self.outbox.append((phone, text))
        return True
