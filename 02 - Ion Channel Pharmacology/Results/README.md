# Simulation results

The CSV files contain measurements from the notebook. Missing numerical values denote undefined measurements, such as peak amplitude when there is no crossing. Concentrations are normalized to the illustrative IC50 of each compound unless a physical unit is specified.

| File | Rows | Contents |
|---|---:|---|
| [parameters.csv](parameters.csv) | 15 | Membrane, stimulus and solver parameters |
| [drug_parameters.csv](drug_parameters.csv) | 4 | Illustrative IC50 values and channel targets |
| [control.csv](control.csv) | 1 | Drug-free response |
| [dose_response.csv](dose_response.csv) | 198 | Response measurements across normalized concentrations |
| [concentrations.csv](concentrations.csv) | 264 | Component concentrations in physical units |
| [waveform_examples.csv](waveform_examples.csv) | 18 | Selected voltage-response measurements |
| [use_calibration.csv](use_calibration.csv) | 2 | Periodic activation calibration |
| [paced_response.csv](paced_response.csv) | 6 | Pulse response at 0.1 IC50 |
| [paced_dose_sensitivity.csv](paced_dose_sensitivity.csv) | 12 | Pulse response across three concentrations |
| [combination_surface.csv](combination_surface.csv) | 324 | TTX-TEA concentration grid |
| [convergence.csv](convergence.csv) | 18 | Fixed-step and DOP853 comparisons |
| [validation.csv](validation.csv) | 74 | Numerical test outcomes |

The reconstructed `simulation_trajectories.npz` contains 33 NumPy arrays used by the analysis. `run_metadata.json` records the numerical environment, working time step and calibration constants.

Run `python Code/restore_trajectories.py` from the project directory to join the twelve archive parts.
