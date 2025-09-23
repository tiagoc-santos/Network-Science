from agent import *
from network.lattice import OriginalLattice
from model import *
from populator import *

Z = 25
N = 20
M = 20
network = OriginalLattice(N, M)

model = SchellingModel(network.graph, Z)

populator = Populator(.75, .37, 2, N*M, 2)

def iterateAndshow(i):
    for _ in range(i):
        model.iterate(populator)
    network.show()

iterateAndshow(57)
