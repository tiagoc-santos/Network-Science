from libpysal import weights
#from contextily import add_basemap
from pathlib import Path
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import matplotlib.colors as mcolors
import geopandas

shape_folder = Path("Manhattan-shp/shape")
points_shp = shape_folder / "points.shp"

if not points_shp.exists():
    raise FileNotFoundError(f"Could not find points shapefile at {points_shp}")

nodes = geopandas.read_file(points_shp)
coordinates = np.column_stack((nodes.geometry.x, nodes.geometry.y))

k = min(20, len(coordinates) - 1)
dist = weights.KNN.from_array(coordinates, k=k)
G = nx.Graph(dist.to_networkx())

for _, _, data in G.edges(data=True):
    data.clear()

largest_cc = max(nx.connected_components(G), key=len)
G = G.subgraph(largest_cc).copy()

#save node positions
positions = dict(zip(G.nodes, coordinates))
positions = {n: positions[n] for n in G.nodes}
nodes = nodes.loc[nodes.index.isin(G.nodes)]

class GeoNetwork:
    def __init__(self, graph, positions, gdf):
        self.graph = graph
        self.positions = positions
        self.gdf = gdf

    def plot(self, agents):
        fig, axes = plt.subplots(1, 2, figsize=(12, 6))

        cmap = mcolors.ListedColormap(["black", "lime", "darkblue"])
        bounds = [0, 1, 2, 3]
        norm = mcolors.BoundaryNorm(bounds, cmap.N)

        node_colors = []
        for node in self.graph.nodes:
            color_val = getattr(agents[node], "color", 0)
            if color_val is None:
                color_val = 0
            node_colors.append(color_val)

        self.gdf.plot(ax=axes[0], color="lightgray")
        nx.draw(
            self.graph,
            pos = self.positions,
            ax=axes[0],
            node_color=node_colors,
            cmap=cmap,
            vmin = 0,
            vmax = 2,
            node_size=10,
            edge_color="lightgray",
            with_labels=False
        )
        sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm)
        sm.set_array([])
        cbar = fig.colorbar(sm, ax=axes[0], ticks=[0.5, 1.5, 2.5])
        cbar.ax.set_yticklabels(["Empty", "Native", "Migrant"])
        axes[0].set_title("Agent Type")
        axes[0].axis("off")

        tolerance_vals = []
        for node in self.graph.nodes:
            tol = getattr(agents[node], "tolerance", 0.0)
            if tol is None:
                tol = 0.0
            tolerance_vals.append(tol)
        
        self.gdf.plot(ax=axes[1], color="lightgray")
        nx.draw(
            self.graph,
            pos=self.positions,
            ax=axes[1],
            node_color=tolerance_vals,
            cmap="viridis",
            node_size=10,
            edge_color="lightgray",
            with_labels=False
        )
        plt.colorbar(
            plt.cm.ScalarMappable(cmap="viridis", norm=plt.Normalize(vmin=0, vmax=1)),
            ax=axes[1]
        )
        axes[1].set_title("Tolerance")
        axes[1].axis("off")
        fig.tight_layout()
        return fig

    def show(self, agents):
        fig = self.plot(agents)
        plt.show()
        plt.close(fig)

    def savefig(self, agents, path):
        fig = self.plot(agents)
        plt.savefig(path)
        plt.close(fig)

# --- Create the network object for the model ---
network = GeoNetwork(G, positions, nodes)

if __name__ == '__main__':
    num_nodes = len(network.graph.nodes)
    print("Number of nodes:", num_nodes)

    degrees = [G.degree(n) for n in G.nodes()]
    plt.hist(degrees, bins=range(min(degrees), max(degrees)+1), align='left', color='skyblue', edgecolor='black')
    plt.show()
