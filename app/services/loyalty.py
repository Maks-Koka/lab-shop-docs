class LoyaltyProgram:
    def __init__(self, points_per_100=5):
        self.points_per_100 = points_per_100
        self.balances = {}

    def add_points(self, email, amount):
        points = int(amount // 100) * self.points_per_100
        self.balances[email] = self.balances.get(email, 0) + points
        return points
