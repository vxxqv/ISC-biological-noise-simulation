# Insulin signaling and biological noise

[![Repository checks](https://github.com/vxxqv/ISC-biological-noise-simulation/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/vxxqv/ISC-biological-noise-simulation/actions/workflows/ci.yml)

[Verification and examples](docs/verification.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

[Project overview](https://vxxqv.github.io/#isc-biological-noise-simulation)

An educational Python simulation comparing an ordinary differential equation baseline with a noisy pathway activation score for insulin signaling. Both are model outputs.

Start with the [deterministic baseline](Ordinary%20differential%20equation%20baseline%20simulation.py), then inspect the [noise simulation](Biological%20noise%20simulation.py) and [plotting script](Plotting%20noise%20measurements.py). Dependencies are listed in [prerequisites](prerequisites).

## Install and run

```bash
python -m pip install numpy scipy matplotlib
python "Ordinary differential equation baseline simulation.py"
python "Biological noise simulation.py"
```

## Example output

Both commands print a pathway activation score for each of the four modeled components. The baseline is deterministic. Repeat the noise command to see how simulated variation affects the scores.

To plot an example, run `python "Plotting noise measurements.py"`. When prompted for each component, enter the reference average, then the three individual trial scores. The script saves four PNGs in the working directory, including `P-INSR_drop_line_plot.png`.

## License

The [MIT License](LICENSE) covers simulation code and its software documentation.
