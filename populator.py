import random
from agent import NoneAgent, Agent

class Populator:
    def __init__(self, pop_den, nat_share, E, N, migColor, tmig = 1000):
        self.pop_den = pop_den
        self.tmig = tmig
        self.color = migColor

        self.Nmax = int(N * pop_den)
        self.Nnat = int(nat_share * self.Nmax)
        self.Nmig = self.Nmax - self.Nnat

        # First wave of migration
        if E > 0:
            self.t1 = int(0.05 * tmig)
            self.tdelta = int(0.9 * tmig / E)
            self.wave_size = int(self.Nmig / E)
        else:
            self.t1 = 1
            self.tdelta = 0
            self.wave_size = self.Nmig

    def focalPoint(self, model):
        focalCandidates = []
        maxNeighboursSameColor = 0
        maxNeighbours = 0

        for node in model.vacant:
            neighbours = model.neighbourAgents(node)
            g = sum(1 for n in neighbours if n.color == self.color)

            if g > maxNeighboursSameColor:
                focalCandidates = [ node ]
                maxNeighboursSameColor = g
            elif g == maxNeighboursSameColor:
                if g == 0:
                    if len(neighbours) > maxNeighbours:
                        focalCandidates = [ node ]
                        maxNeighbours = len(neighbours)
                    elif len(neighbours) == maxNeighbours:
                        focalCandidates.append(node)
                else:
                    focalCandidates.append(node)

        return random.choice(focalCandidates)
        
    def bestNeighbour(self, model, node, Pb):
        '''Algorithm 4 Find the neighbouring site with the greatest population density'''
        vacantNeighbours = [n for n in model.graph[node] if model.graph.nodes[n]["agent"] is NoneAgent and not n in Pb ]

        if len(vacantNeighbours) > 0:
            locations = []
            maxDensity = 0

            for p in vacantNeighbours:
                d = len(model.neighbourAgents(p)) / len(model.graph[p])

                if d > maxDensity:
                    maxDensity = d
                    locations = [ p ]
                elif d == maxDensity:
                    locations.append(p)

            return random.choice(locations)
        else:
            return self.bestNeighbour(model, random.choice([n for n in model.graph[node]]), Pb)


    def migrantLocations(self, focal, model):
        locations = [ focal ]
        while len(locations) < self.wave_size:
            locations.append(self.bestNeighbour(model, focal, locations))
        return locations

    def nativeLocations(self, model):
        return random.sample(model.vacant, self.Nnat)

    def iterate(self, model):
        if model.t > self.tmig:
            return

        if model.t == 1:
            for n in self.nativeLocations(model):
                model.placeAgent(n, Agent(1, 0.5))
        if model.t > self.t1:
            if self.tdelta > 0 and (model.t - self.t1) % self.tdelta == 0:
                print("Other migration at t=", model.t)
                for n in self.migrantLocations(self.focalPoint(model), model):
                    model.placeAgent(n, Agent(self.color, 0.5))
        elif model.t == self.t1:
            print("First migration at t=", model.t)
            for n in self.migrantLocations(self.focalPoint(model), model):
                model.placeAgent(n, Agent(self.color, 0.5))

