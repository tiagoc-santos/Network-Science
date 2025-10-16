from agent import *
from network.lattice import OriginalLattice
from model import *
from populator import *
import random
from network import lisbon_geo
from network import newyork_geo

class Simulation:
    def __init__(self):
        # Number of tiles considered when moving
        self.Z = random.randint(25, 125)
        # Size of Lattice
        self.N = 50
        self.M = 50
        # Final density after migrations
        self.PopDen = random.randint(75, 98) / 100.0
        # Final percentage of natives after migrations
        self.NatShare = random.randint(2, 98) / 100.0
        # Number of migrant waves
        self.E = random.choice([0, 1, 4, 15, 100])

        # Delta Tolerance
        self.toleranceDelta = random.uniform(1e-3, 1e-2)

        self.tmig = 1000
        self.tmax = 5000

        self.images = True

    def run(self, number=1, seed=None, graph='newyork'):

        if (graph == 'lattice'):
            network=OriginalLattice(self.N, self.M)
        elif (graph == 'lisbon'):
            network=lisbon_geo.network
            num_nodes = network.graph.number_of_nodes()
            self.z = random.randint(int(0.01*num_nodes),int(0.05*num_nodes))
        elif (graph == 'newyork'):
            network= newyork_geo.network
            num_nodes = network.graph.number_of_nodes()
            self.z = random.randint(int(0.01*num_nodes),int(0.05*num_nodes))
        else:
            network=OriginalLattice(self.N, self.M)

        model = SchellingModel(network, self.Z, self.toleranceDelta)
        populator = Populator(self.PopDen, self.NatShare, self.E, network.graph.number_of_nodes(), 2, tmig=self.tmig)

        if seed is not None:
            random.seed(seed)

        import os

        if not os.path.exists("runs"):
            os.makedirs("runs")

        self.runN = number
        while os.path.exists(f"runs/run{self.runN:03d}"):
            self.runN += 1

        print(f"Starting run {self.runN}.")

        runFolder = f"runs/run{self.runN:03d}"

        os.makedirs(runFolder)

        with open(f"{runFolder}/config.txt", 'w') as file:
            file.write(
                f"Z={self.Z}\n"
                f"PopDen={self.PopDen}\n"
                f"NatShare={self.NatShare}\n"
                f"E={self.E}\n"
                f"toleranceDelta={self.toleranceDelta}\n"
            )

        def iterateN(n, showInterval=0):
            for i in range(n):
                model.iterate(populator)
                if showInterval != 0 and i % showInterval == 0:
                    model.savefig(f"{runFolder}/{model.t:04d}.png")

        def saveGif():
            from PIL import Image
            # List of image filenames (sorted)
            image_files = sorted([f for f in os.listdir(runFolder) if f.endswith('.png')])

            # Open the first image to get dimensions
            first_image = Image.open(f"{runFolder}/{image_files[0]}")

            # Create a list of image objects
            images = [Image.open(f"{runFolder}/{f}") for f in image_files]

            # Save as GIF
            output_filename = f"{runFolder}/output.gif"
            images[0].save(
                output_filename,
                save_all=True,
                append_images=images[1:],
                duration=500,  # Duration between frames in milliseconds
                loop=0        # 0 means loop forever
            )

        if self.images:
            iterateN(self.tmax, 100)
            saveGif()
        else:
            iterateN(self.tmax)


        csv_file = f"{runFolder}/Z{self.Z}PD{int(self.PopDen * 100)}N{int(100*self.NatShare)}E{self.E}df{self.toleranceDelta:.2e}{graph}.csv"
        model.dataToCSV(csv_file)

        import graph
        graph.graph(csv_file, f"{runFolder}/data.png")

        print(f"Ended run {self.runN}.")


if __name__ == '__main__':
    sim = Simulation()
    sim.run()
