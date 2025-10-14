import networkx as nx
from agent import NoneAgent
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors

def neighbours(i_, j_, n, m):
    ij_ = j_ * n + i_

    def generate_neighbours(i, j):
        ij = j * n + i
        """The 3 x 3 Moore neighbourhood in cartesian coordinates"""
        if i > 0:
            yield (i - 1, j)
            if j < m - 1:
                yield (i - 1, j + 1)
            else:
                yield (i - 1, 0)

            if j > 0:
                yield (i - 1, j - 1)
            else:
                yield (i - 1, m - 1)
        else:
            yield (n - 1, j)
            if j < m - 1:
                yield (n - 1, j + 1)
            else:
                yield (n - 1, 0)

            if j > 0:
                yield (n - 1, j - 1)
            else:
                yield (n - 1, m - 1)
            

        if i < n - 1:
            yield (i + 1, j)
            if j < m - 1:
                yield (i + 1, j + 1)
            else:
                yield (i + 1, 0)
            if j > 0:
                yield (i + 1, j - 1)
            else:
                yield (i + 1, m - 1)
        else:
            yield (0, j)
            if j < m - 1:
                yield (0, j + 1)
            else:
                yield (0, 0)
            if j > 0:
                yield (0, j - 1)
            else:
                yield (0, m - 1)
    
        if j > 0:
            yield (i, j - 1)
        else:
            yield (i, m - 1)

        if j < m - 1:
            yield (i, j + 1)
        else:
            yield (i, 0)

    def generate_neighbours_twice(i, j):
        """The 5 x 5 Moore neighbourhood in cartesian coordinates"""
        for ii, jj in generate_neighbours(i, j):
            yield from generate_neighbours(ii, jj)

    return {
        j * n + i for i, j in generate_neighbours_twice(i_, j_) if (i, j) != (i_, j_)
    }

class OriginalLattice:
    def __init__(self, n, m):
        self.n = n
        self.m = m
        self.graph = nx.Graph()
        self.graph.add_nodes_from(i for i in range(n * m))
        self.graph.add_edges_from(
            (j * n + i, x)
            for i in range(n)
            for j in range(m)
            for x in neighbours(i, j, n, m)
        )

    def print(self, agents):
        for i in range(self.n * self.m):
            print(agents[i].color, end=" ")
            if (i + 1) % self.n == 0:
                print()  # Newline

    def plot(self, agents):
        fig, axes = plt.subplots(1, 2, figsize=(12, 5))  # 1 row, 2 columns

        cmap = mcolors.ListedColormap(["white", "lime", "darkblue"])
        bounds = [0, 1, 2, 3]
        norm = mcolors.BoundaryNorm(bounds, cmap.N)

        grid_colors = [
                [agents[j * self.n + i].color for j in range(self.m)]
                for i in range(self.n)
        ]
        im1 = axes[0].imshow(grid_colors, cmap=cmap, norm=norm)
        cbar1 = fig.colorbar(im1, ax=axes[0], ticks=[0.5, 1.5, 2.5])
        cbar1.ax.set_yticklabels(["Empty", "Native", "Migrant"])
        axes[0].set_title("Agent Type")

        grid_tolerance = [
                [agents[j * self.n + i].tolerance for j in range(self.m)]
                for i in range(self.n)
        ]
        im2 = axes[1].imshow(grid_tolerance, vmin=0.0, vmax=1.0, cmap="viridis")
        fig.colorbar(im2, ax=axes[1])
        axes[1].set_title("Threshold")

    def show(self, agents):
        self.plot(agents)
        plt.show()
        plt.close()

    def savefig(self, agents, path):
        self.plot(agents)
        plt.savefig(path)
        plt.close()
