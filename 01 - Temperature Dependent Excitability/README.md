# Temperature Dependent Excitability

Temperature alters neuronal excitability by changing the time scale of ion-channel activation and inactivation. This project examines the consequences of accelerated Hodgkin-Huxley gating for the membrane response, paired-pulse recovery and propagation along a cylindrical axon. A locally increased capacitive and conductive load is used to illustrate temperature-sensitive conduction failure.

## Results

![Temperature dependence of membrane excitation](Figures/01_Membrane_Excitability.png)

At 6.3 °C, the membrane generates seven sodium-supported events during a 100 ms, 10 µA/cm² current step. At 27 °C and above, this current is insufficient to elicit an event. When the applied current is adjusted to 1.25 times the temperature-specific threshold, the first response becomes narrower and its amplitude decreases with temperature.

| Temperature (°C) | Step threshold (µA/cm²) | FWHM (ms) | Conduction velocity (m/s) |
|---:|---:|---:|---:|
| 6.3 | 2.241 | 1.428 | 3.670 |
| 27 | 12.477 | 0.263 | 6.724 |
| 32 | 26.801 | 0.220 | 6.674 |
| 37 | 71.429 | 0.175 | — |
| 42 | 179.785 | 0.154 | — |

The threshold refers to the sodium-supported -20 mV crossing criterion. Widths are measured at 1.25 times this threshold. The dash denotes failure of distal propagation under the specified cable stimulus.

The loaded axon conducts at 27 °C but fails at 28 °C, although the homogeneous axon conducts at both temperatures. These findings are specific to the model and the stimulation protocol. The [project report](Report/Report.md) contains the equations, experimental protocols, all seven figures, numerical comparisons and links to the complete tables.

## Files and execution

- [Notebook](Notebooks/01-Temperature%20Dependent%20Excitability.ipynb): complete simulation and analysis.
- [Code](Code/temperature_model.py): membrane and cable functions extracted from the notebook.
- [Figures](Figures/): all seven figures in PNG, PDF and SVG.
- [Results](Results/): thirteen CSV tables, simulation trajectories and run information.
- [Tests](Tests/test_temperature_model.py): selected numerical tests for the standalone solvers.
- [References](References/References.md): literature used in the model and its interpretation.

The notebook runs on a CPU in Google Colab or a local Jupyter environment. For a local installation, run the following commands from the project directory using Python 3.13:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s Tests -v
python -m jupyter notebook
```

Open the notebook and execute the cells in order. A local run writes to `Temperature_Dependent_Excitability_Output/`, leaving the archived results intact. The notebook includes 62 numerical checks; the separate test module covers equilibrium, gating kinetics, the membrane solution and thermal conduction failure.

The trajectory archive is stored in six consecutive binary parts because the original file could not be transferred in a single request. To recover the original NumPy archive without rerunning the simulations:

```bash
python Code/restore_trajectories.py
```

The script verifies the SHA-256 digest before writing `Results/simulation_trajectories.npz`. The reconstructed archive contains the 49 original arrays.
