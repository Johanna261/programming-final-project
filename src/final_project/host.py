class Host:
    def __init__(self, host_id, place, city, profits=0):
        self.host_id = host_id
        self.city = city
        self.profits = profits
        self.area = place.area
        self.assets = {place.place_id}

    def update_profits(self):
        # TODO (Member 2)
        pass

    def make_bids(self):
        # TODO (Member 2): return list of bid dictionaries
        bids = []
        return bids
class Host:
    def __init__(self, host_id, place, city, profits=0):
        self.host_id = host_id
        self.city = city
        self.profits = profits
        self.area = place.area
        self.assets = {place.place_id}

    def update_profits(self):
        for pid in self.assets:
            place = self.city.places[pid]
            self.profits += place.rate * place.occupancy

    def make_bids(self):
        opportunities = set()
        for pid in self.assets:
            opportunities.update(self.city.places[pid].neighbours)
        opportunities -= self.assets

        bids = []
        for pid in sorted(opportunities):
            place = self.city.places[pid]
            ask_price = place.price[max(place.price)]  # most recent sale price
            if self.profits >= ask_price:
                bids.append({
                    'place_id': pid,
                    'seller_id': place.host_id,
                    'buyer_id': self.host_id,
                    'spread': self.profits - ask_price,
                    'bid_price': self.profits,
                })
        return bids