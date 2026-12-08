# Neural Circuit Motifs

Six two-neuron circuits are simulated with Hodgkin-Huxley membrane dynamics and delayed, exponential synaptic conductances. A 100 ms current step drives the source neuron, and a separate dual-drive protocol examines inhibition when the target is already active. I compare firing rates, spike timing, trial reliability, and temporal filtering across uncoupled, reciprocal, feedforward, and feedback circuits.

## Notebook

[Neural Circuit Motifs](Notebooks/04-Neural-Circuit-Motifs.ipynb) contains the model, simulation protocols, numerical checks, and executed outputs.

## Results

At 10 µA/cm², the uncoupled source fires at 70 Hz. Feedforward excitation recruits the target at 70 Hz with a first-spike lag of 3.12 ms; feedback inhibition lowers both firing rates to 50 Hz. With source and target currents of 10 and 8 µA/cm², respectively, feedforward inhibition reduces the target rate from 70 to 10 Hz without changing source firing.

### Step responses

![Voltage trajectories for six circuit motifs under source-only stimulation.](Figures/01_Motif_Step_Responses.png)

Voltage trajectories for six circuit motifs under source-only stimulation. [PDF](Figures/01_Motif_Step_Responses.pdf).

### Input-output gain

![Firing-rate curves and finite-difference gain.](Figures/02_Input_Output_and_Gain.png)

Firing-rate curves and finite-difference gain. [PDF](Figures/02_Input_Output_and_Gain.pdf).

### Trial reliability

![Response probabilities under trial-to-trial current variability.](Figures/03_Trial_Reliability.png)

Response probabilities under trial-to-trial current variability. [PDF](Figures/03_Trial_Reliability.pdf).

### Synchrony and inhibition

![Spike timing and inhibitory effects under source-only and dual-drive protocols.](Figures/04_Synchrony_and_Inhibition.png)

Spike timing and inhibitory effects under source-only and dual-drive protocols. [PDF](Figures/04_Synchrony_and_Inhibition.pdf).

### Temporal filtering

![Responses to steps of different widths and trains of pulses.](Figures/05_Temporal_Filtering.png)

Responses to steps of different widths and trains of pulses. [PDF](Figures/05_Temporal_Filtering.pdf).

### Numerical accuracy

![Comparison of fixed-step and adaptive integration.](Figures/06_Numerical_Validation.png)

Comparison of fixed-step and adaptive integration. [PDF](Figures/06_Numerical_Validation.pdf).

The [Results](Results) directory contains the CSV tables and run metadata from a rerun of the notebook. Vector versions of all six figures are available in [Figures](Figures). The 77 simulation arrays are stored in seven compressed NumPy archives under [Results/trajectories](Results/trajectories). Each archive can be opened with `numpy.load`; the archives have distinct array keys and can be combined to recover the full dataset.

## Running the notebook

Install the Python dependencies with `pip install -r requirements.txt` and run the notebook in Jupyter or Google Colab. The notebook saves its figures and numerical results to the output directory.

## Limitations

The model uses classical squid-axon kinetics and fixed exponential synapses. Firing rates, gain, and response probabilities depend on the stimulus protocol and the 100 ms observation window; the long-term stability of the recurrent circuits remains open.
