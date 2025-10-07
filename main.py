from agent import *
from network.lattice import OriginalLattice
from model import *
from populator import *
import random

# Number of tiles considered when moving
Z = random.randint(25, 125)
# Size of Lattice
N = 50
M = 50
# Final density after migrations
PopDen = random.randint(75, 98) / 100.0
# Final percentage of natives after migrations
NatShare = random.randint(2, 98) / 100.0
# Number of migrant waves
E = random.choice([0, 1, 4, 15, 100])

# Delta Tolerance
toleranceDelta = random.randint(1, 100) * 1e-5

tmig = 1000
tmax = 4000

images = True

def randomize():
    # Number of tiles considered when moving
    Z = random.randint(25, 125)
    # Final density after migrations
    PopDen = random.randint(75, 98) / 100.0
    # Final percentage of natives after migrations
    NatShare = random.randint(2, 98) / 100.0
    # Number of migrant waves
    E = random.choice([0, 1, 4, 15, 100])

    # Delta Tolerance
    toleranceDelta = random.randint(1, 100) * 1e-5

def runSim(number=1):
    model = SchellingModel(OriginalLattice(N, M), Z, toleranceDelta)
    populator = Populator(PopDen, NatShare, E, N * M, 2, tmig=tmig)

    import os

    if not os.path.exists("runs"):
        os.makedirs("runs")

    run = number
    while os.path.exists(f"runs/run{run:03d}"):
        run += 1

    run = f"runs/run{run:03d}"

    os.makedirs(run)

    with open(f"{run}/config.txt", 'w') as file:
        file.write(
            f"Z={Z}\n"
            f"PopDen={PopDen}\n"
            f"NatShare={NatShare}\n"
            f"E={E}\n"
            f"toleranceDelta={toleranceDelta}\n"
        )

    def iterateN(n, showInterval=0):
        for i in range(n):
            model.iterate(populator)
            if showInterval != 0 and i % showInterval == 0:
                model.savefig(f"{run}/{model.t:04d}.png")

    def saveGif():
        from PIL import Image
        # List of image filenames (sorted)
        image_files = sorted([f for f in os.listdir(run) if f.endswith('.png')])

        # Open the first image to get dimensions
        first_image = Image.open(f"{run}/{image_files[0]}")

        # Create a list of image objects
        images = [Image.open(f"{run}/{f}") for f in image_files]

        # Save as GIF
        output_filename = f"{run}/output.gif"
        images[0].save(
            output_filename,
            save_all=True,
            append_images=images[1:],
            duration=500,  # Duration between frames in milliseconds
            loop=0        # 0 means loop forever
        )

    if images:
        iterateN(tmax, 100)
        saveGif()
    else:
        iterateN(tmax)


    csv_file = f"{run}/Z{Z}PD{PopDen}N{NatShare}E{E}df{toleranceDelta}L2D.csv"
    model.dataToCSV(csv_file)

    import graph
    graph.graph(csv_file, f"{run}/data.png")

if __name__ == '__main__':
    runSim()