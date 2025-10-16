import os
from multiprocessing import Pool
import random
from main import Simulation
import sys


def run(simId, graph):

    random.seed(simId)

    sim = Simulation()

    sim.images = False

    sim.NatShare = random.choice([random.randint(20, 30), random.randint(70, 80)]) / 100.0

    sim.run(simId, graph=graph)

if __name__ == '__main__':

    allowed_graphs = ['lattice', 'lisbon', 'newyork']

    # Number of runs
    number = int(sys.argv[1]) if len(sys.argv) > 1 else 5

    graph = sys.argv[2] if len(sys.argv) > 2 else 'newyork'

    if not graph in allowed_graphs:
        print(f"Error: {graph} is not one of the available graphs:")
        print(allowed_graphs)
        exit(1)

    simId = 1
    while os.path.exists(f"runs/run{simId:03d}"):
        simId += 1

    with Pool(processes=8) as pool:
        pool.starmap(run, map(lambda i: (i, graph), range(simId, simId+number)))
