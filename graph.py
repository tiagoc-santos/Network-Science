import csv
import matplotlib.pyplot as plt
import numpy as np
import sys

allTolMeans = []

color = {
    'Tolerance for color 1': 'green',
    'Tolerance for color 2': 'blue'
}

names = {
    'Tolerance for color 1': 'native',
    'Tolerance for color 2': 'migrant'
}

def graph(csv_file, output=None, title=''):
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
                    floats[header[col]] = list(map(lambda s: 1 - float(s), s.split(":")))
            all_floats.append(floats)
        means = [{key: np.mean(v) for key, v in f.items()} for f in all_floats]
        return means

    # === TOLERANCE ===
    means = extract(tol_cols)
    allTolMeans.append(means)

    keys = sorted({k for d in means for k in d.keys()})
    plt.figure()
    for key in keys:
        y_values = [d.get(key, None) for d in means]
        x_values = [i * 10 for i in range(len(y_values))]
        plt.plot(x_values, y_values, label=names[key], marker='o', color=color[key])

    # Add labels and legend
    plt.xlabel('Time')
    plt.ylabel('1 - Threshold')
    plt.title('Plot of Series')
    plt.legend()
    plt.grid(True)
    plt.ylim(0.0, 1.0)

    if output is not None:
        # Show the plot
        plt.savefig(f"tolerance_{output}")
        plt.close()

    # mor_means = extract(seg_cols)
    # mor_keys = sorted({k for d in mor_means for k in d.keys()})
    # plt.figure()
    # for key in mor_keys:
    #     y_values = [d.get(key, None) for d in mor_means]
    #     x_values = [i * 10 for i in range(len(y_values))]
    #     plt.plot(x_values, y_values, label=header[key], marker='o')
    # plt.xlabel('Time')
    # plt.title('Segregation')
    # plt.grid(True)
    # plt.ylim(0, 1.0)

    # if output is not None:
    #     # Show the plot
    #     plt.savefig(f"moran_{output}")
    #     plt.close()

def meanGraph(output, title=''):

    ## Extract all unique keys
    keys = set()
    for d in allTolMeans[0]:
        keys.update(d.keys())

    # For each key, extract the values (use None if key is missing)
    for key in keys:
        means = ([d.get(key, None) for d in i if d.get(key, None) is not None] for i in zip(*allTolMeans))
        y_values = [np.median(i) if len(i) != 0 else None for i in means]

        x_values = [i * 10 for i in range(len(y_values))]
        plt.plot(x_values, y_values, label=key, marker='o', color=color[key])
    

    # Add labels and legend
    plt.xlabel('Time')
    plt.ylabel('Mean 1 - Threshold')
    plt.title(title)
    plt.legend()
    plt.grid(True)
    plt.ylim(0.0, 1.0)

    # Show the plot
    plt.savefig(output)
    plt.close()


if __name__ == '__main__':

    files = sys.argv[1:]
    final_output = "output"
    ext = "png"

    if files[0].split('.')[-1] in ["png", "pdf"]:
        final_output = '.'.join(files[0].split('.')[:-1])
        files = files[1:]

    files = []

    title = "Mean tolerance level through time"

    for arg in sys.argv[1:]:
        s = arg.split('.')
        if s[-1] in ["png", "pdf"]:
            final_output = '.'.join(arg.split('.')[:-1])
            ext = s[-1]
        elif s[-1] in ["csv"]:
            files.append(arg)
        else:
            title = arg

    # for file in files:
    #     output = file.split('.')
    #     output[-1] = "png"
    #     output = '.'.join(output)
    #     graph(file, output)


    for file in files:
        graph(file)
    # Show the plot
    plt.title(title)
    plt.savefig(f"{final_output}_all.{ext}")
    plt.close()

    meanGraph(f"{final_output}.{ext}", title)

