import os
from multiprocessing import Pool
def run(simId):
    import main

    main.randomize()

    main.NatShare = 0.25

    main.runSim(simId)

if __name__ == '__main__':

    # Number of runs
    number = 10

    simId = 1 # Number of the first run
    while os.path.exists(f"runs/run{simId:03d}"):
        simId += 1

    with Pool(processes=4) as pool:
        pool.map(run, range(simId, simId+number))
