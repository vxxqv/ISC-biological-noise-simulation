# Verify the project and inspect an example

## Install and check

From the repository root, use Python 3.12. A fresh virtual environment keeps the check independent of other projects.

```bash
python -m venv .venv
# macOS or Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install numpy scipy matplotlib
python -m unittest discover -s tests -v
```

The CI check verifies that all four expected scores are present and finite on the supported scientific Python stack.

## Example

Run `python "Ordinary differential equation baseline simulation.py"` to inspect the four baseline scores.

Report deviations with a model input and the output it produced. The example represents an idealized signaling model.

For the full workflow and project context, see the [README](../README.md).
