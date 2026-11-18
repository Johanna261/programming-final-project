import pandas as pd

from .place import Place
from .host import Host


class City:
    def __init__(self, size, area_rates):
        self.size = size
        self.area_rates = area_rates
        self.step = 0

    def initialize(self):
        # TODO (Member 3): self.places, self.hosts
        pass

    def approve_bids(self, bids):
        # TODO (Member 4)
        transactions = []
        return transactions

    def execute_transactions(self, transactions):
        # TODO (Member 4)
        pass

    def clear_market(self):
        # TODO (Member 3)
        transactions = []
        return transactions

    def iterate(self):
        # TODO (Member 3)
        self.step += 1
        return self.clear_market()
