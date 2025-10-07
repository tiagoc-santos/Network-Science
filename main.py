from agent import *
from network.lattice import OriginalLattice
from model import *
from populator import *

# Number of tiles considered when moving
Z = 125
# Size of Lattice
N = 50
M = 50
# Final density after migrations
PopDen = 0.88
# Final percentage of natives after migrations
NatShare = 0.75
# Number of migrant waves
E = 1
# Delta Tolerance
toleranceDelta = 0.6 / 100.0

tmig = 1000
tmax = 4000

model = SchellingModel(OriginalLattice(N, M), Z, toleranceDelta)

populator = Populator(PopDen, NatShare, E, N * M, 2, tmig=tmig)

import os

if not os.path.exists("runs"):
    os.makedirs("runs")

run = 1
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

def iterateAndshow(n, interval=0):
    for i in range(n):
        model.iterate(populator)
        if interval != 0 and i % interval == 0:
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

iterateAndshow(tmax, 100)

saveGif()
model.dataToCSV(f"{run}/data.csv")

import graph
graph.graph(f"{run}/data.csv", f"{run}/data.png")

