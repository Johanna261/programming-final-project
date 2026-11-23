class Host:
    """A host who owns one or more places in the city.

    Author: Ksenia Vibe (kseniavibe12)
    """

    def __init__(self, host_id, place, city, profits=0):
        self.host_id = host_id
        self.city = city
        self.profits = profits
        self.area = place.area          # area of the first place
        self.assets = {place.place_id}  # ids of all places the host owns

    def update_profits(self):
        """Add the monthly income of all owned places to profits."""
        for pid in self.assets:
            place = self.city.places[pid]
            # income per month = price per night * nights booked
            self.profits += place.rate * place.occupancy

    def make_bids(self):
        """Return a list of bids for neighbouring places the host can afford."""
        # places next to one of my places that I don't own yet
        opportunities = set()
        for pid in self.assets:
            opportunities.update(self.city.places[pid].neighbours)
        opportunities -= self.assets

        bids = []
        # sorted, so the order is the same in every run
        for pid in sorted(opportunities):
            place = self.city.places[pid]
            # last sale price = entry with the highest step
            ask_price = place.price[max(place.price)]
            if self.profits >= ask_price:
                bids.append({
                    'place_id': pid,
                    'seller_id': place.host_id,
                    'buyer_id': self.host_id,
                    'spread': self.profits - ask_price,
                    'bid_price': self.profits,
                })
        return bids