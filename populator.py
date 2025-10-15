import random
from agent import Agent

TOLERANCE_MAX = 0.95
TOLERANCE_MIN = 0.05


def getNewTolerance():
    return random.uniform(TOLERANCE_MIN, TOLERANCE_MAX)

class Populator:
    def __init__(self, pop_den, nat_share, E, N, migColor, tmig=1000):
        self.pop_den = pop_den
        self.tmig = tmig
        self.color = migColor

        self.Nmax = int(N * pop_den)
        self.Nnat = int(nat_share * self.Nmax)
        self.Nmig = self.Nmax - self.Nnat

        # First wave of migration
        if E > 0:
            self.t1 = int(0.1 * tmig)
            self.wave_sizes = [int(self.Nmig / E) for i in range(E)]
            self.tdelta = int(0.9 * tmig / E)

            if E > 1:
                while sum(self.wave_sizes) < self.Nmig - 1:
                    self.wave_sizes[random.randint(0, E-1)] += 1
        else:
            self.t1 = 1
            self.tdelta = 0
            self.wave_sizes = [self.Nmig]

    def focalPoint(self, model):
        focalCandidates = []
        maxNeighboursSameColor = 0
        maxNeighbours = 0

        for node in model.vacant:
            neighbours = model.neighbourAgents(node)
            g = sum(1 for n in neighbours if n.color == self.color)

            if g > maxNeighboursSameColor:
                focalCandidates = [node]
                maxNeighboursSameColor = g
            elif g == maxNeighboursSameColor:
                if g == 0:
                    if len(neighbours) > maxNeighbours:
                        focalCandidates = [node]
                        maxNeighbours = len(neighbours)
                    elif len(neighbours) == maxNeighbours:
                        focalCandidates.append(node)
                else:
                    focalCandidates.append(node)

        return random.choice(focalCandidates)

    def bestNeighbour(self, model, node, Pb):

        while True:
            """Algorithm 4 Find the neighbouring site with the greatest population density"""
            vacantNeighbours = [
                n for n in model.graph[node] if (n in model.vacant and not n in Pb)
            ]

            if len(vacantNeighbours) == 0:
                node = random.choice([n for n in model.graph[node]])
                continue
                # return self.bestNeighbour(model, random.choice([n for n in model.graph[node]]), Pb)

            l = []
            maxDensity = 0

            for p in vacantNeighbours:
                d = len(model.neighbourAgents(p)) / len(model.graph[p])

                if d > maxDensity:
                    maxDensity = d
                    l = [p]
                elif d == maxDensity:
                    l.append(p)

            return random.choice(l)

    def migrantLocations(self, focal, model):
        locations = [focal]
        size = self.wave_sizes.pop()
        while len(locations) < size:
            locations.append(self.bestNeighbour(model, focal, locations))
        return locations

    def iterate(self, model):
        if model.t > self.tmig:
            return False

        if model.t == 1:
            for n in model.chooseVacantSites(self.Nnat):
                model.placeAgent(n, Agent(1, getNewTolerance()))
            
            # If E = 0 place migrants randomly like natives
            if self.t1 == 1:
                for n in model.chooseVacantSites(self.Nmig):
                    model.placeAgent(n, Agent(self.color, getNewTolerance()))
                return True

        # Stop doing migrations after tmig ticks
        if model.t >= self.tmig:
            return False

            

        if (model.t == self.t1) or (
            model.t > self.t1
            and self.tdelta > 0
            and (model.t - self.t1) % self.tdelta == 0
        ):
            focal = self.focalPoint(model)
            # print("Migration at t=", model.t)
            # print(f"Focal Point: i={focal % 50} j={focal // 50}")
            for n in self.migrantLocations(focal, model):
                model.placeAgent(n, Agent(self.color, getNewTolerance()))
            return True
        return False
