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
