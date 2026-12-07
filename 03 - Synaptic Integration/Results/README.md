# Results

The CSV files contain the model parameters, isolated postsynaptic potentials, spatial and temporal summation, firing thresholds, inhibitory timing, firing probabilities, numerical convergence, validation results and a table of principal measurements. The parameter values and software versions used for the run are recorded in `run_metadata.json`.

The compressed NumPy archive contains 16 arrays, including the time grids, voltage trajectories and spike masks. It is stored in three consecutive binary parts. Run `python Code/restore_trajectories.py` from the project directory to concatenate them into `Results/simulation_trajectories.npz`.
