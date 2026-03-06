import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# ----------------------------
# CONFIG
# ----------------------------

NUM_CITIES = 20
NUM_TRUCKS = 5
WORLD_SIZE = 100
TRUCK_SPEED = 0.8

# ----------------------------
# CITY CLASS
# ----------------------------

class City:

    def __init__(self, id, x, y):
        self.id = id
        self.x = x
        self.y = y


# ----------------------------
# TRUCK CLASS
# ----------------------------

class Truck:

    def __init__(self, id, x, y):
        self.id = id
        self.x = x
        self.y = y
        self.target_city = None

    def choose_target(self, cities):
        self.target_city = np.random.choice(cities)

    def move(self):

        if self.target_city is None:
            return

        dx = self.target_city.x - self.x
        dy = self.target_city.y - self.y

        distance = np.sqrt(dx**2 + dy**2)

        if distance < TRUCK_SPEED:
            self.x = self.target_city.x
            self.y = self.target_city.y
            self.target_city = None
            return

        self.x += TRUCK_SPEED * dx / distance
        self.y += TRUCK_SPEED * dy / distance


# ----------------------------
# WORLD GENERATION
# ----------------------------

cities = []

for i in range(NUM_CITIES):

    x = np.random.uniform(0, WORLD_SIZE)
    y = np.random.uniform(0, WORLD_SIZE)

    cities.append(City(i, x, y))


trucks = []

for i in range(NUM_TRUCKS):

    start_city = np.random.choice(cities)

    trucks.append(
        Truck(
            i,
            start_city.x,
            start_city.y
        )
    )

# ----------------------------
# SIMULATION LOOP
# ----------------------------

plt.ion()
fig, ax = plt.subplots()

for step in range(500):

    for truck in trucks:

        if truck.target_city is None:
            truck.choose_target(cities)

        truck.move()

    ax.clear()

    # draw cities
    city_x = [c.x for c in cities]
    city_y = [c.y for c in cities]

    ax.scatter(city_x, city_y, s=80)

    # label cities
    for c in cities:
        ax.text(c.x + 1, c.y + 1, str(c.id), fontsize=8)

    # draw trucks
    truck_x = [t.x for t in trucks]
    truck_y = [t.y for t in trucks]

    ax.scatter(truck_x, truck_y, s=120, marker="s")

    ax.set_xlim(0, WORLD_SIZE)
    ax.set_ylim(0, WORLD_SIZE)

    ax.set_title(f"City Logistics Simulation — Step {step}")

    plt.pause(0.05)

plt.ioff()
plt.show()