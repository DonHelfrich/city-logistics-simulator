import numpy as np
import matplotlib.pyplot as plt
import random

from logistics.city import City
from logistics.truck import Truck
from logistics.job import Job
from logistics.freight import FREIGHT_TYPES
from logistics.dispatcher import Dispatcher

np.random.seed(42)

# ----------------------------
# CONFIG
# ----------------------------

NUM_CITIES = 20
NUM_TRUCKS = 5
WORLD_SIZE = 100
TRUCK_SPEED = 0.8
JOB_SPAWN_PROB = 0.05

event_log = []
MAX_LOG_LINES = 10


# ----------------------------
# WORLD SETUP
# ----------------------------

cities = []

for i in range(NUM_CITIES):
    x = np.random.uniform(0, WORLD_SIZE)
    y = np.random.uniform(0, WORLD_SIZE)
    cities.append(City(i, x, y))

trucks = []

for i in range(NUM_TRUCKS):
    start = random.choice(cities)
    trucks.append(Truck(i, start.x, start.y))

jobs = []

dispatcher = Dispatcher()

# ----------------------------
# SIMULATION LOOP
# ----------------------------

plt.ion()
fig, ax = plt.subplots(figsize=(12, 8))
plt.subplots_adjust(right=0.75)

for step in range(500):

    # spawn jobs
    if random.random() < JOB_SPAWN_PROB:

        pickup = random.choice(cities)
        delivery = random.choice(cities)

        if pickup != delivery:
            freight = random.choice(FREIGHT_TYPES)
            reward = random.randint(50,150)

            jobs.append(Job(pickup, delivery, freight, reward))

    # trucks choose jobs
    
    dispatcher.assign_jobs(trucks, jobs, event_log)
    #for truck in trucks:
    #    if truck.state == "IDLE":
    #        truck.choose_job(jobs, event_log)

    # update trucks
    for truck in trucks:
        truck.update(TRUCK_SPEED, event_log)

    ax.clear()

    # draw cities
    city_x = [c.x for c in cities]
    city_y = [c.y for c in cities]
    ax.scatter(city_x, city_y, s=80)

    for c in cities:
        ax.text(c.x+1, c.y+1, str(c.id), fontsize=8)

    # draw jobs (pickup points)
    job_x = [j.pickup.x for j in jobs if not j.claimed]
    job_y = [j.pickup.y for j in jobs if not j.claimed]

    ax.scatter(job_x, job_y, s=40, marker="x")

    # draw job lines
    for j in jobs:
        ax.plot([j.pickup.x, j.delivery.x], [j.pickup.y, j.delivery.y], 'k--', alpha=0.5)

    # draw trucks
    for t in trucks:
        ax.scatter(t.x, t.y, s=120, marker="s")

        # label truck
        ax.text(t.x+1, t.y+1, f"T{t.id}", fontsize=9)

    # ----------------------------
    # DRAW EVENT LOG
    # ----------------------------

    log_text = "\n".join(event_log[-MAX_LOG_LINES:])

    ax.text(
        1.02, 0.5,                      # position (right side of plot)
        log_text,
        transform=ax.transAxes,         # important: keeps it fixed on screen
        fontsize=9,
        verticalalignment='center',
        bbox=dict(facecolor='white', alpha=0.7)
    )

    ax.set_xlim(0, WORLD_SIZE)
    ax.set_ylim(0, WORLD_SIZE)
    ax.set_title(f"Logistics Simulation — Step {step}")

    plt.pause(0.05)

plt.ioff()
plt.show()