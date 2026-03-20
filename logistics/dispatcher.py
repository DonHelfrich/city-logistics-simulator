import numpy as np
from scipy.optimize import linear_sum_assignment

class Dispatcher:

    def __init__(self, reward_weight=0.1):
        self.reward_weight = reward_weight

    def compute_cost_matrix(self, trucks, jobs):

        available_jobs = [j for j in jobs if not j.claimed]
        idle_trucks = [t for t in trucks if t.state == "IDLE"]

        if not available_jobs or not idle_trucks:
            return None, idle_trucks, available_jobs

        cost_matrix = np.zeros((len(idle_trucks), len(available_jobs)))

        for i, truck in enumerate(idle_trucks):
            for j, job in enumerate(available_jobs):

                to_pickup = np.hypot(job.pickup.x - truck.x,
                                    job.pickup.y - truck.y)

                delivery_dist = np.hypot(job.delivery.x - job.pickup.x,
                                        job.delivery.y - job.pickup.y)

                cost = to_pickup + delivery_dist - self.reward_weight * job.reward

                cost_matrix[i, j] = cost

        return cost_matrix, idle_trucks, available_jobs

    def assign_jobs(self, trucks, jobs, log):

        result = self.compute_cost_matrix(trucks, jobs)

        if result is None:
            return

        cost_matrix, idle_trucks, available_jobs = result

        if cost_matrix is None or cost_matrix.size == 0:
            return

        row_ind, col_ind = linear_sum_assignment(cost_matrix)

        for r, c in zip(row_ind, col_ind):

            truck = idle_trucks[r]
            job = available_jobs[c]

            job.claimed = True
            truck.current_job = job
            truck.state = "MOVING_TO_PICKUP"

            log.append(
                f"[DISPATCH] T{truck.id} → {job.pickup.id}->{job.delivery.id} "
                f"(reward={job.reward})"
            )