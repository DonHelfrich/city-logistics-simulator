class Job:

    def __init__(self, pickup, delivery, freight, reward):
        self.pickup = pickup
        self.delivery = delivery
        self.freight = freight
        self.reward = reward
        self.claimed = False