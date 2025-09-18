from agent import *
from lattice import OriginalLattice
from model import *

Z = 25

network = OriginalLattice(10, 10)

model = SchellingModel(network.graph, Z)

model.placeAgent(1, Agent(1, 0.5))
model.placeAgent(50, Agent(1, 0.5))
model.placeAgent(10, Agent(1, 0.5))


network.print()

def iterateAndPrint():
    model.iterate()
    network.print()

