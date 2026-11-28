# Insulin signaling and biological noise

[Project overview](https://vxxqv.github.io/#isc-biological-noise-simulation)

An educational Python simulation comparing an ordinary differential equation baseline with a noisy pathway activation score for insulin signaling. Both are model outputs.

Start with the [deterministic baseline](Ordinary%20differential%20equation%20baseline%20simulation.py), then inspect the [noise simulation](Biological%20noise%20simulation.py) and [plotting script](Plotting%20noise%20measurements.py). Dependencies are listed in [prerequisites](prerequisites).

## Run locally

Install NumPy, SciPy, and Matplotlib with `python -m pip install numpy scipy matplotlib`. Run the baseline with `python "Ordinary differential equation baseline simulation.py"`. Run `python "Biological noise simulation.py"` for a noisy example. To generate the plots, run `python "Plotting noise measurements.py"` and enter an average and three trial scores for each protein.

## License

The [MIT License](LICENSE) covers simulation code and its software documentation.
