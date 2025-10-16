import csv
import matplotlib.pyplot as plt
import numpy as np
import sys

allMeans = []

color = {
    'Tolerance for color 1': 'green',
    'Tolerance for color 2': 'blue',
    'Segregation for color 1': 'orange',
    'Segregation for color 2': 'orange',
    'Segregation': 'orange',
}

names = {
    'Tolerance for color 1': 'native tolerance',
    'Tolerance for color 2': 'migrant tolerance',
    'Segregation for color 1': 'segregation',
    'Segregation for color 2': 'segregation',
    'Segregation': 'segregation',
}

def graph(csv_file, output=None, title='', tolerance=True, segregation=True):
    with open(csv_file, "r") as file:
        reader = csv.reader(file)
        header = next(reader)
        data = list(map(tuple, reader))

    tol_cols = [i for i, h in enumerate(header) if "Tolerance" in h]
    seg_cols = [i for i, h in enumerate(header) if "Segregation" in h]

    def extract(columns, data):
        all_floats = []
        i = 0
        for tup in data:
            # i += 1
            # if i % 10 == 1:
            #     continue
            floats = {}
            for col in columns:
                s = tup[col].strip()
                if s != "":
                    floats[header[col]] = list(map(float, s.split(":")))
            all_floats.append(floats)
        means = [{key: np.mean(v) for key, v in f.items()} for f in all_floats]
        return means

    # === TOLERANCE ===
    if tolerance:
        means = [{k: 1 - v for k, v in d.items()} for d in extract(tol_cols, data)]
        allMeans.append(means)

        keys = sorted({k for d in means for k in d.keys()})
        # plt.figure()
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
            file_output = output.split('/')
            file_output[-1] = f"tolerance_{file_output[-1]}"
            plt.savefig('/'.join(file_output))
            plt.close()

    # === SEGREGATION ===
    if segregation:
        mor_means = extract(seg_cols, data)
        mor_keys = sorted({k for d in mor_means for k in d.keys()})
        allMeans.append(mor_means)

        for key in mor_keys:
            y_values = [d.get(key, None) for d in mor_means]
            x_values = [i * 10 for i in range(len(y_values))]
            plt.plot(x_values, y_values, label=names[key], marker='o')
        plt.xlabel('Time')
        plt.title('Segregation')
        plt.grid(True)
        plt.ylim(0, 1.0)

        if output is not None:
            # Show the plot
            file_output = output.split('/')
            file_output[-1] = f"moran_{file_output[-1]}"
            plt.savefig('/'.join(file_output))
            plt.close()

def meanGraph(output, title='', ylabel=''):

    ## Extract all unique keys
    keys = allMeans[0][-1].keys()

    # For each key, extract the values (use None if key is missing)
    for key in keys:
        means = [[d.get(key, None) for d in i if d.get(key, None) is not None] for i in zip(*allMeans)]
        
        # Calculate mean and confidence intervals
        y_values = []
        ci_lower = []
        ci_upper = []
        x_values = []
        
        for idx, i in enumerate(means):
            if len(i) != 0:
                mean_val = np.median(i)
                std_err = np.std(i) / np.sqrt(len(i))  # Standard error
                ci = 1.96 * std_err  # 95% confidence interval
                
                y_values.append(mean_val)
                ci_lower.append(mean_val - ci)
                ci_upper.append(mean_val + ci)
                x_values.append(idx * 10)
        
        plt.plot(x_values, y_values, label=names[key], marker='o', color=color[key])

        # Add confidence interval as shaded area
        plt.fill_between(x_values, ci_lower, ci_upper, color=color[key], alpha=0.2)
    

    # Add labels and legend
    plt.xlabel('Time')
    plt.ylabel(ylabel)
    plt.title(title)
    plt.legend()
    plt.grid(True)
    plt.ylim(0.0, 1.0)

    # Show the plot
    plt.savefig(output)
    plt.close()

def plot_degree(G): 
    degrees = [G.degree(n) for n in G.nodes()]
    plt.hist(degrees, bins=range(max(degrees)+1), align='left', color='skyblue', edgecolor='black')
    plt.show()

if __name__ == '__main__':

    final_output = "output"
    ext = "png"

    files = []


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

    # title = "Mean tolerance level through time"

    for file in files:
        graph(file, segregation=False)

    # Show the plot
    plt.title(title)
    plt.savefig(f"tolerance_{final_output}_all.{ext}")
    plt.close()

    meanGraph(f"tolerance_{final_output}.{ext}", title=title, ylabel='Mean 1 - Threshold')

    # title = "Mean segregation through time"
    
    allMeans = []

    for file in files:
        graph(file, tolerance=False)

    # Show the plot
    plt.title(title)
    plt.savefig(f"moran_{final_output}_all.{ext}")
    plt.close()

    meanGraph(f"moran_{final_output}.{ext}", title=title, ylabel='Segregation')


