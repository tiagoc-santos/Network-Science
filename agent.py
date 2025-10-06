class NoneAgent:
    def satisfaction(node=None):
        return True


NoneAgent.color = 0
NoneAgent.tolerance = -1


class Agent:
    def __init__(self, color, tolerance):
        self.color = color
        self.tolerance = tolerance  # Minimum threshold portion of same color neighbours

    def isSatisfied(self, neighbours):
        """Calculate whether a node is satisfied with a given set of neighbour Agents"""

        # Despite not being mentioned in the paper, in the paper's implementation,
        # an agent is unhappy if it has no neighbours
        if len(neighbours) == 0:
            return False

        # Percentage of same color neighbours
        g = sum(1 for n in neighbours if n.color == self.color) / len(neighbours)

        u = g >= self.tolerance

        # print("g=", g)
        # print("u=", u)
        # print("neighbours=", neighbours)

        return u
