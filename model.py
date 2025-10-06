from agent import NoneAgent
import random

TOLERANCE_MAX = 0.93
TOLERANCE_MIN = 0.05
SATISFIED_MOVE_P = 0.01


class SchellingModel:
    def __init__(self, network, z, toleranceDelta):
        self.network = network
        self.graph = network.graph
        self.vacant = list(self.graph.nodes)
        self.occupied = []
        self.agents = [NoneAgent for i in self.graph.nodes]
        self.z = z
        self.toleranceDelta = toleranceDelta
        self.t = 0
        self.pastData = {
            "tolerance": [],
        }

    def chooseVacantSites(self, z):
        """RandomlyChooseVacantSites(z)"""
        return random.sample(self.vacant, z)

    def placeAgent(self, node, agent):
        """Place agent in node"""
        self.vacant.remove(node)
        self.occupied.append(node)
        self.agents[node] = agent

    def removeAgent(self, node):
        """Remove agent from node"""
        self.vacant.append(node)
        self.occupied.remove(node)
        self.agents[node] = NoneAgent

    def neighbourAgents(self, node):
        return [
                self.agents[n]
                for n in self.graph[node]
                if self.agents[n] is not NoneAgent
            ]

    def agentMove(self, node):
        """Algorithm 1 Movement rule for agent node"""

        agent = self.agents[node]

        # Choose randomly Z vacant candidate locations
        l = self.chooseVacantSites(min(self.z, len(self.vacant)))

        # Check if candidate locations fit satisfaction criteria
        l_ = [n for n in l if agent.isSatisfied(self.neighbourAgents(n))]

        if len(l_) == 0:
            # Agent found no fit locations
            # print("Agent found no fit locations")
            return

        new_node = random.choice(l_)
        self.removeAgent(node)
        self.placeAgent(new_node, agent)

    def agentDecision(self, node):
        """Algorithm 2 Decision rule for agent in node"""

        agent = self.agents[node]

        neighbours = self.neighbourAgents(node)

        satisfied = agent.isSatisfied(neighbours)

        # At least one neighbour outgrup agent?
        if sum(1 for a in neighbours if a.color != agent.color) > 0:
            if satisfied:
                # Increase tolerance if agent is happy
                # print("Agent is satisfied")
                agent.tolerance = max(agent.tolerance - self.toleranceDelta, TOLERANCE_MIN)
        else:
            # Tolerance decreases if neighbourhood is same color as agent
            # print("Agent is in segregated neighbourhood")
            agent.tolerance = min(agent.tolerance + self.toleranceDelta, TOLERANCE_MAX)

        # Why is this different than the pseudocode? The only pratical differences
        # is that agents with no other-color neighbours will still randomly move,
        # as described in the paper, and as is in the code they actually used.
        if satisfied:
            # Increase tolerance if agent is happy
            # print("Agent is satisfied")
            if random.random() <= SATISFIED_MOVE_P:
                # print("Agent is satisfied")
                # There's a chance satisfied agents still move
                new_node = self.chooseVacantSites(1)[0]
                self.removeAgent(node)
                self.placeAgent(new_node, agent)
        else:
            # print("Agent is not satisfied, will attempt moving")
            self.agentMove(node)

    def iterate(self, populator):
        self.t += 1

        migration = populator.iterate(self)

        # We are copying instead of iterating because
        # this list will be modified during execution
        nodes = list(self.occupied)
        # And we then shuffle as in the paper
        random.shuffle(nodes)
        for node in nodes:
            self.agentDecision(node)

        if (self.t - 1) % 10 == 0:
            # Calculate mean tolerance for each color
            tolerances = {
                1: [],
                2: []
            }
        
            for node in self.occupied:
                agent = self.agents[node]
                tolerances.setdefault(agent.color, []).append(agent.tolerance)

            self.pastData["tolerance"].append(tolerances)

        return migration

    def print(self):
        self.network.print(self.agents)

    def show(self):
        self.network.show(self.agents)

    def savefig(self, path):
        self.network.savefig(self.agents, path)

    def dataToCSV(self, path):
        with open(path, "w") as file:
            colors = self.pastData["tolerance"][-1].keys()
            for c in colors:
                file.write(f"Tolerance for color {c},")
            file.write("\n")

            for line in self.pastData["tolerance"]:
                for c in colors:
                    if c in line:
                        file.write(":".join([f"{t:.3f}" for t in line[c]]))
                    file.write(",")
                file.write("\n")

