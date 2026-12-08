# Hebbian Learning and Associative Conditioning

I use a two-neuron rate model to examine associative learning through a bounded Hebbian rule. The simulations compare paired and unpaired stimuli, a fixed-weight control, and a longer stimulus gap.

[Open the executed notebook](Notebooks/08-Hebbian-Learning-and-Associative-Conditioning.ipynb)

## Results

### Stimulus timing

![Stimulus timing](Figures/01_Experimental_Protocol.png)

The paired inputs overlap for 150 ms; the unpaired US begins 1 s after CS onset. Both protocols include a 2 s intertrial interval.

### Firing-rate dynamics

![Firing-rate dynamics](Figures/02_Rate_Dynamics.png)

Presynaptic and postsynaptic responses on the first and last training trials. Overlapping activity during paired training strengthens the excitatory connection.

### Synaptic weight and coactivity

![Synaptic weight and coactivity](Figures/03_Learning_Trajectories.png)

The paired weight increases from 0.100 to 0.9524 over 200 trials and crosses the finite-pulse threshold after trial 98. The unpaired and frozen weights stay near 0.100.

### Conditioned response

![Conditioned response](Figures/04_Conditioning_Probes.png)

After paired training, the CS alone elicits a postsynaptic peak of 3.798 Hz. The initial, unpaired, and frozen CS-only responses remain silent; the US-only trace provides the unconditioned response.

### Rate and spike-count correlations

![Rate and spike-count correlations](Figures/05_Activity_Correlation.png)

At 20 ms bin width, paired rate and synthetic spike-count correlations are 0.854 and 0.127, respectively. The raster and bin-width comparison illustrate how a Poisson readout changes the measured correlation.

### Learning rate and stimulus lag

![Learning rate and stimulus lag](Figures/06_Parameter_Sensitivity.png)

The final weight and CS-only peak are evaluated across eight onset lags and four learning rates. Longer lags reduce the overlap available to drive potentiation.

The [Results](Results) directory contains the numerical tables, time-step comparisons, and simulation parameters. All 33 numerical checks pass.

## Running the notebook

Install dependencies with `pip install -r requirements.txt` and run the notebook in Jupyter or Google Colab. The notebook also generates the compressed trajectory archive.

## Limitations

The model describes a deterministic rate-dependent potentiation mechanism without depression or homeostasis. Synthetic Poisson spikes are sampled from the rate trajectories, and the plasticity rule itself has no dependence on individual spike times.
