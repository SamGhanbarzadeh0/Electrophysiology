# Hebbian Learning and Associative Conditioning

A two-neuron rate model with a bounded Hebbian synapse. I compare paired and unpaired stimulation to examine how coincident neural activity changes synaptic strength and the response to a conditioned stimulus (CS).

[Executed notebook](Notebooks/08-Hebbian-Learning-and-Associative-Conditioning.ipynb)

## Results

### Stimulus timing

![Paired and unpaired stimulation protocols](Figures/01_Experimental_Protocol.png)

The conditioned and unconditioned inputs overlap for 150 ms during paired training. In the unpaired condition, their onsets are separated by 1 s.

### Firing-rate dynamics

![Presynaptic and postsynaptic rate trajectories](Figures/02_Rate_Dynamics.png)

The first and last training trials show how the postsynaptic response develops as the excitatory synapse strengthens. Responses in the unpaired condition change very little over training.

### Synaptic weight and coactivity

![Weight evolution and Hebbian coactivity](Figures/03_Learning_Trajectories.png)

Over 200 paired trials, the weight increases from 0.100 to 0.9524 and crosses the finite-pulse threshold at trial 98. The unpaired and fixed-weight controls remain near their initial values.

### Conditioned response

![CS-only and US-only responses](Figures/04_Conditioning_Probes.png)

After paired training, the CS alone produces a postsynaptic peak of 3.798 Hz. The corresponding response is absent before training and after the unpaired and fixed-weight protocols.

### Rate and spike-count correlations

![Rate and synthetic spike-count correlations](Figures/05_Activity_Correlation.png)

With 20 ms bins, the paired rate correlation is 0.854, while the mean correlation of the synthetic Poisson spike counts is 0.127. The rate correlation rises by only 0.0054 relative to the fixed-weight control despite the substantial increase in synaptic strength.

### Learning rate and stimulus lag

![Sensitivity to stimulus lag and learning rate](Figures/06_Parameter_Sensitivity.png)

The parameter sweep covers eight onset lags and five learning rates. Longer lags generally reduce potentiation; increasing the learning rate allows some intermediate lags to produce a conditioned response.

The [results](Results) include the trialwise measurements, parameter sweep, and numerical comparisons. The figures are also available in PDF and SVG format in [Figures](Figures).

## Running the notebook

Install the dependencies with `pip install -r requirements.txt` and run the notebook in Jupyter or Google Colab. The simulation also saves a compressed trajectory archive.

## Limitations

The deterministic rate model includes bounded potentiation but no synaptic depression, extinction, or homeostatic mechanism. Synthetic spikes are generated from the rate trajectories; their timing plays no role in the learning rule. The parameter values are illustrative, and the sensitivity sweep uses a 2 ms integration step.
