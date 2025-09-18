class NoneAgent:
    def satisfaction(node = None):
        return True

NoneAgent.color = 0
NoneAgent.location = None
NoneAgent.tolerance = 1

class Agent:
    def __init__(self, color, tolerance):
        self.color = color
        self.tolerance = tolerance # Minimum percentage of same color neighbours

    def isSatisfied(self, neighbours):
        '''Calculate whether a node is satisfied with a given set of neighbour Agents'''

        # List of neighbour's agent colors
        # neighbours = [ x.agent.color for x in node.local_neighbourhood() if x.agent is not NoneAgent ]

        # Despite not being mentioned in the paper, in the paper's code,
        # an agent is unhappy if it has no neighbours
        if len(neighbours) == 0:
            return False

        # Percentage of same color neighbours
        g = sum(1 for n in neighbours if n.color == self.color) / len(neighbours)

        u = g >= self.tolerance

        if False:
            print("g=", g)
            print("u=", u)
            print("neighbours=", neighbours)

        return u
