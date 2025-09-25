from agent import *
from network.lattice import OriginalLattice
from model import *
from populator import *

Z = 25
N = 50
M = 50
network = OriginalLattice(N, M)

model = SchellingModel(network, Z)

populator = Populator(0.75, 0.37, 5, N * M, 2)


def iterateAndshow(i):
    for _ in range(i):
        model.iterate(populator)
    #     if model.iterate(populator):
    #         model.show()
    # model.show()


iterateAndshow(1000)
