import os
from multiprocessing import Pool
import random
from main import Simulation
import sys

def run(simId):

    sim = Simulation()

    sim.images = False

    sim.NatShare = random.choice([random.randint(70, 80)]) / 100.0

    sim.E = random.choice([100])

    sim.run(simId)

if __name__ == '__main__':

    # Number of runs
    number = 5

    simId = int(sys.argv[1]) if len(sys.argv) > 1 else 1 # Number of the first run
    while os.path.exists(f"runs/run{simId:03d}"):
        simId += 1

    with Pool(processes=5) as pool:
        pool.map(run, range(simId, simId+number))
