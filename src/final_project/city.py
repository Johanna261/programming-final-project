import pandas as pd

from .place import Place
from .host import Host


class City:
    def __init__(self, size, area_rates):
        self.size = size
        self.area_rates = area_rates
        self.step = 0
        self.use_v1 = False      #Change the variable named USE_V1 in main.py for True to use the modified bid approval method

    def initialize(self):
        self.places = [
            Place(pid, pid, self)
            for pid in range(self.size * self.size)
        ]
        for place in self.places:
            place.setup()

        self.hosts = [
            Host(place.place_id, place, self)
            for place in self.places
        ]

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

    # Rule change (v1): local preference.
    # Same-area buyers get a priority bonus of 10% of their bid_price for each match:
    #   - "neighbour": the buyer comes from the area where the place is
    #   - "acquaintance": the buyer comes from the same area as the seller
    # The bonus only changes the order in which bids are evaluated;
    # the buyer still pays their original bid_price.
    def approve_bids_v1(self, bids):
        if not bids:
            return []

        for bid in bids:
            buyer_area = self.hosts[bid["buyer_id"]].area     # buyer's area of origin
            seller_area = self.hosts[bid["seller_id"]].area   # seller's area of origin
            place_area = self.places[bid["place_id"]].area    # area where the place is

            bid_value = bid["spread"]
            if place_area == buyer_area:      # "neighbour" bonus
                bid_value += 0.1 * bid["bid_price"]
            if buyer_area == seller_area:     # "acquaintance" bonus
                bid_value += 0.1 * bid["bid_price"]
            bid["bid_value"] = bid_value

        df = pd.DataFrame(bids)
        df = df.sort_values("bid_value", ascending=False)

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
        bids = []
        for host in self.hosts:
            bids.extend(host.make_bids())

        if self.use_v1 == False:
            transactions = self.approve_bids(bids)
        else:
            transactions = self.approve_bids_v1(bids)
        if transactions:
            self.execute_transactions(transactions)
        return transactions

    def iterate(self):
        self.step += 1
        for place in self.places:
            place.update_occupancy()
        for host in self.hosts:
            host.update_profits()
        return self.clear_market()
    
