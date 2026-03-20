import numpy as np

class Truck:

    def __init__(self, id, x, y):
        self.id = id
        self.x = x
        self.y = y

        self.state = "IDLE"
        self.current_job = None
        self.timer = 0

    def distance_to(self, city):
        return np.hypot(city.x - self.x, city.y - self.y)

    def choose_job(self, jobs, log):

        available_jobs = [j for j in jobs if not j.claimed]

        if not available_jobs:
            return

        job = min(available_jobs, key=lambda j: self.distance_to(j.pickup))

        job.claimed = True
        self.current_job = job
        self.state = "MOVING_TO_PICKUP"

        log.append(
            f"T{self.id} accepted job: {job.pickup.id} → {job.delivery.id} ({job.freight.name})"
        )

    def move_toward(self, target, speed):

        dx = target.x - self.x
        dy = target.y - self.y

        dist = np.hypot(dx, dy)

        if dist < speed:
            self.x = target.x
            self.y = target.y
            return True

        self.x += speed * dx / dist
        self.y += speed * dy / dist

        return False

    def update(self, speed, log):

        if self.state == "IDLE":
            return

        if self.state == "MOVING_TO_PICKUP":
            arrived = self.move_toward(self.current_job.pickup, speed)

            if arrived:
                self.state = "LOADING"
                self.timer = self.current_job.freight.load_time

                log.append(
                    f"T{self.id} arrived pickup {self.current_job.pickup.id}"
                )

        elif self.state == "LOADING":
            self.timer -= 1

            if self.timer <= 0:
                self.state = "MOVING_TO_DELIVERY"

                log.append(
                    f"T{self.id} loaded {self.current_job.freight.name}"
                )

        elif self.state == "MOVING_TO_DELIVERY":
            arrived = self.move_toward(self.current_job.delivery, speed)

            if arrived:
                self.state = "UNLOADING"
                self.timer = self.current_job.freight.unload_time

        elif self.state == "UNLOADING":

            self.timer -= 1

            if self.timer <= 0:

                log.append(
                    f"T{self.id} completed job"
                )
                            
                self.state = "IDLE"
                self.current_job = None