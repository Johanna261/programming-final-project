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
        if not bids:
            return []

        df = pd.DataFrame(bids)
        df = df.sort_values("spread", ascending=False)

        sold_places = set()
        buyers = set()
        transactions = []

        for bid in df.to_dict("records"):
            if bid["place_id"] in sold_places:
                continue
            if bid["buyer_id"] in buyers:
                continue
            sold_places.add(bid["place_id"])
            buyers.add(bid["buyer_id"])
            transactions.append(bid)

        return transactions

    def execute_transactions(self, transactions):
        for bid in transactions:
            buyer = self.hosts[bid["buyer_id"]]
            seller = self.hosts[bid["seller_id"]]
            place = self.places[bid["place_id"]]

            seller.profits += bid["bid_price"]
            buyer.profits -= bid["bid_price"]

            buyer.assets.add(bid["place_id"])
            seller.assets.remove(bid["place_id"])

            place.host_id = bid["buyer_id"]
            place.price[self.step] = bid["bid_price"]

    def clear_market(self):
        # TODO (Member 3)
        transactions = []
        return transactions

    def iterate(self):
        # TODO (Member 3)
        self.step += 1
        return self.clear_market()
