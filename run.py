import os
from multiprocessing import Pool
import random
from main import Simulation
import sys

def run(simId):

    random.seed(simId)

    sim = Simulation()

    sim.images = False

    sim.NatShare = random.choice([random.randint(20, 30), random.randint(70, 80)]) / 100.0

    sim.run(simId)

if __name__ == '__main__':

    # Number of runs
    number = int(sys.argv[1]) if len(sys.argv) > 1 else 5

    simId = 1
    while os.path.exists(f"runs/run{simId:03d}"):
        simId += 1

    with Pool(processes=5) as pool:
        pool.map(run, range(simId, simId+number))
