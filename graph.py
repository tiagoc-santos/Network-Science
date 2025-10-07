import csv
import matplotlib.pyplot as plt
import numpy as np
import sys

allMeans = []

names = {
    1: 'native',
    2: 'migrant'
}

color = {
    'native': 'green',
    'migrant': 'blue'
}

def graph(csv_file, output):
    with open(csv_file, "r") as file:
        reader = csv.reader(file)
        header = next(reader)
        data = list(map(tuple, reader))

    tol_cols = [i for i, h in enumerate(header) if "Tolerance" in h]
    seg_cols = [i for i, h in enumerate(header) if "Segregation" in h]

    def extract(columns):
        all_floats = []
        for tup in data:
            floats = {}
            for col in columns:
                s = tup[col].strip()
                if s != "":
                    floats[col] = list(map(float, s.split(":")))
            all_floats.append(floats)
        means = [{key: np.mean(v) for key, v in f.items()} for f in all_floats]
        return means

    # === TOLERANCE ===
    means = extract(tol_cols)
    allMeans.append(means)

    keys = sorted({k for d in means for k in d.keys()})
    plt.figure()
    for key in keys:
        y_values = [d.get(key, None) for d in means]
        x_values = [i * 10 for i in range(len(y_values))]
        plt.plot(x_values, y_values, label=header[key], marker='o', color=color[key])

    # Add labels and legend
    plt.xlabel('Time')
    plt.ylabel('Threshold')
    plt.title('Plot of Series')
    plt.legend()
    plt.grid(True)
    plt.ylim(0.0, 1.0)

    plt.savefig(f"tolerance_{output}")
    plt.close()

    mor_means = extract(seg_cols)
    mor_keys = sorted({k for d in mor_means for k in d.keys()})
    plt.figure()
    for key in mor_keys:
        y_values = [d.get(key, None) for d in mor_means]
        x_values = [i * 10 for i in range(len(y_values))]
        plt.plot(x_values, y_values, label=header[key], marker='o')
    plt.xlabel('Time')
    plt.title('Segregation')
    plt.grid(True)
    plt.ylim(0, 1.0)

    plt.savefig(f"moran_{output}")
    plt.close()

def meanGraph(output):

    ## Extract all unique keys
    keys = set()
    for d in allMeans[0]:
        keys.update(d.keys())

    # For each key, extract the values (use None if key is missing)
    for key in keys:
        y_values = [np.mean([d.get(key, None) for d in i if d.get(key, None) is not None]) for i in zip(*allMeans)]

        x_values = [i * 10 for i in range(len(y_values))]
        plt.plot(x_values, y_values, label=key, marker='o', color=color[key])
    

    # Add labels and legend
    plt.xlabel('Time')
    plt.ylabel('Mean Threshold')
    plt.title('Plot of Series')
    plt.legend()
    plt.grid(True)
    plt.ylim(0.0, 1.0)

    # Show the plot
    plt.savefig(output)
    plt.close()


if __name__ == '__main__':
    for file in sys.argv[1:]:
        output = file.split('.')
        output[-1] = "png"
        output = '.'.join(output)
        graph(file, output)
    meanGraph("output.png")
