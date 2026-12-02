import random


class Place:
    def __init__(self, place_id, host_id, city):
        self.place_id = place_id
        self.host_id = host_id
        self.city = city

    def setup(self):
        size = self.city.size
        x = self.place_id % size    # column
        y = self.place_id // size   # row (0 = bottom)

        # Neighbours: all 8 surrounding cells that lie inside the grid
        self.neighbours = []
        for dy in [-1, 0, 1]:
            for dx in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue  # skip the place itself
                nx, ny = x + dx, y + dy
                if 0 <= nx < size and 0 <= ny < size:
                    self.neighbours.append(ny * size + nx)

        # Area: 0 = bottom-left, 1 = bottom-right, 2 = top-left, 3 = top-right
        half = size // 2
        self.area = 2 * (y >= half) + (x >= half)

        # Nightly rate drawn from the area's interval
        low, high = self.city.area_rates[self.area]
        self.rate = random.randint(low, high)

        # Price history: initial sale price at step 0
        self.price = {0: 900 * self.rate}

    def update_occupancy(self):
        # Mean nightly rate of all places in the same area
        area_rates = [p.rate for p in self.city.places if p.area == self.area]
        area_mean = sum(area_rates) / len(area_rates)

        # Above-average rate -> fewer booked days per month
        if self.rate > area_mean:
            self.occupancy = random.randint(5, 15)
        else:
            self.occupancy = random.randint(10, 20)
            