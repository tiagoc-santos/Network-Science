from agent import *
from network.lattice import OriginalLattice
from model import *
from populator import *

Z = 25
N = 50
M = 50

model = SchellingModel(OriginalLattice(N, M), Z)

populator = Populator(0.75, 0.5, 5, N * M, 2)

import os

if not os.path.exists("runs"):
    os.makedirs("runs")

run = 1
while os.path.exists(f"runs/run{run:03d}"):
    run += 1

run = f"runs/run{run:03d}"

os.makedirs(run)


def iterateAndshow(n, interval):
    for i in range(n):
        model.iterate(populator)
        if i % interval == 0:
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

iterateAndshow(1000, 10)
saveGif()
