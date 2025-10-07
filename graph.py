import csv
import matplotlib.pyplot as plt
import numpy as np


def graph(csv_file, output):
    with open(csv_file, "r") as file:
        reader = csv.reader(file)
        data = list(map(tuple, reader))[1:]

    # Extract all floats from all strings in all tuples
    all_floats = []
    for tup in data:
        floats = {}
        for i, s in enumerate(tup):
            if s != '':
                floats[i+1] = list(map(lambda x: float(x), s.split(':')))
        all_floats.append(floats)

    means = [{key: np.mean(floats) for key, floats in i.items()} for i in all_floats]

    ## Extract all unique keys
    keys = set()
    for d in means:
        keys.update(d.keys())

    # For each key, extract the values (use None if key is missing)
    for key in keys:
        y_values = [d.get(key, None) for d in means]
        x_values = [i * 10 for i in range(len(y_values))]
        plt.plot(x_values, y_values, label=key, marker='o')

    # Add labels and legend
    plt.xlabel('Time')
    plt.ylabel('Threshold')
    plt.title('Plot of Series')
    plt.legend()
    plt.grid(True)
    plt.ylim(0.0, 1.0)

    # Show the plot
    plt.savefig(output)
