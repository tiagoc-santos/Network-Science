# Schelling model with Adaptative Tolerance

This is a Python implementation of an agent-based Schelling model with adaptative tolerance as described in the paper [A Schelling model with adaptive tolerance](https://doi.org/10.1371/journal.pone.0193950).

## Dependencies
The simulations where run in python 3.13 and the following packages:
- NetworkX
- Matplotlib
- Libpysal

Or if possible the shell.nix can be used.

## Running
To run a single simulation simply run `main.py`:
```sh
python main.py
```

To run a batch of many runs deterministically, try for example:

```sh
python run.py 200 lattice
```

Parameters can be further edited in `run.py` or `main.py`.

## Results
Results and further discussion can be found in the accompanying paper [here](A_Schelling_Model_with_Adaptive_Tolerance_Applied_to_Modern_Cities.pdf).

## Final Grade

- 19.2/20