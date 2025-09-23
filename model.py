from agent import NoneAgent
import random

TOLERANCE_MAX = 0.95
TOLERANCE_MIN = 0.05
TOLERANCE_DELTA = 0.1
SATISFIED_MOVE_P = 0.01

class SchellingModel:
    def __init__(self, graph, z):
        self.graph = graph
        self.vacant = list(graph.nodes)
        self.occupied = []
        self.z = z
        self.t = 0

    def chooseVacantSites(self, z):
        '''RandomlyChooseVacantSites(z)'''
        return random.sample(self.vacant, z)

    def placeAgent(self, node, agent):
        '''Place agent in node'''
        self.vacant.remove(node)
        self.occupied.append(node)
        self.graph.nodes[node]['agent'] = agent

    def removeAgent(self, node):
        '''Remove agent from node'''
        self.vacant.append(node)
        self.occupied.remove(node)
        self.graph.nodes[node]['agent'] = NoneAgent

    def neighbourAgents(self, node):
        '''List of adjacent agents'''
        return [ 
            self.graph.nodes[n]["agent"] for n in self.graph[node] 
            if self.graph.nodes[n]["agent"] is not NoneAgent
        ]

    def agentMove(self, node):
        '''Algorithm 1 Movement rule for agent node'''

        agent = self.graph.nodes[node]["agent"]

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
        '''Algorithm 2 Decision rule for agent in node'''

        agent = self.graph.nodes[node]["agent"]

        neighbours = self.neighbourAgents(node)

        satisfied = agent.isSatisfied(neighbours)

        # At least one neighbour outgrup agent?
        if sum(1 for a in neighbours if a.color != agent.color) > 0:
            if satisfied:
                # Increase tolerance if agent is happy
                # print("Agent is satisfied")
                agent.tolerance = min(agent.tolerance+TOLERANCE_DELTA, TOLERANCE_MAX)
        else:
            # Tolerance decreases if neighbourhood is same color as agent
            # print("Agent is in segregated neighbourhood")
            agent.tolerance = max(agent.tolerance-TOLERANCE_DELTA, TOLERANCE_MIN)

        # Why is this different than the pseudocode? The only pratical differences
        # is that agents with no other-color neighbours will still randomly move,
        # as described in the paper, and as is in the code they actually used.
        if satisfied:
            # Increase tolerance if agent is happy
            # print("Agent is satisfied")
            agent.tolerance = min(agent.tolerance+TOLERANCE_DELTA, TOLERANCE_MAX)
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

        populator.iterate(self)

        # We are copying instead of iterating because
        # this list will be modified during execution
        nodes = list(self.occupied)
        for node in nodes:
            self.agentDecision(node)
