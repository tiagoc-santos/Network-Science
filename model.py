from agent import NoneAgent
import random
import numpy as np

TOLERANCE_MAX = 0.95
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
            # mean tolerance
            tolerances = {1: [], 2: []}
            for node in self.occupied:
                agent = self.agents[node]
                tolerances.setdefault(agent.color, []).append(agent.tolerance)
            self.pastData["tolerance"].append(tolerances)

            # segregation index for each colour
            segregation = {}
            for color in [1, 2]:
                segregation[color] = self.segregation_index(color)
            self.pastData.setdefault("segregation", []).append(segregation)

        return migration
    
    def segregation_index(self, color):
        agents = self.agents
        nodes = self.occupied # non empty nodes
        nodeSet = set(self.occupied)

        if len(nodes) <= 1:
            return 0.0

        # --- 1. Color values for all agents (0 = blue, 1 = green)
        c = np.array([agents[i].color for i in nodes])
        c_bar = np.mean(c)  # mean color value (fraction of green agents)

        # --- 2. Compute spatial weight matrix and numerator
        num = 0.0
        W = 0.0  # total weight (sum of w_ij)
        for i in nodes:
            for j in self.graph[i]:
                if j in nodeSet and i != j:
                    num += (agents[i].color - c_bar) * (agents[j].color - c_bar)
                    W += 1.0

        if W == 0:
            return 0.0

        denom = np.sum((c - c_bar) ** 2)
        if denom == 0:
            return 0.0

        # --- 4. Moran’s I formula
        N = len(nodes)
        M_t = (N / W) * (num / denom)
        return M_t

    def print(self):
        self.network.print(self.agents)

    def show(self):
        self.network.show(self.agents)

    def savefig(self, path):
        self.network.savefig(self.agents, path)

    def dataToCSV(self, path):
        with open(path, "w") as file:
            colors = sorted(self.pastData["tolerance"][-1].keys())
            for c in colors:
                file.write(f"Tolerance for color {c},")
            for c in colors:
                file.write(f"Segregation for color {c},")
            file.write("\n")

            for i in range(len(self.pastData["tolerance"])):
                tol_line = self.pastData["tolerance"][i]
                mor_line = self.pastData["segregation"][i]

                for c in colors:
                    vals = tol_line.get(c, [])
                    file.write(":".join(f"{v:.3f}" for v in vals))
                    file.write(",")
                for c in colors:
                    file.write(f"{mor_line.get(c,0.0):.4f},")
                file.write("\n")

