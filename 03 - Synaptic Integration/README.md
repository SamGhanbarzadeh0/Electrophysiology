# Synaptic Integration

A conductance-based leaky integrate-and-fire neuron with alpha-function synaptic conductances is used to examine excitatory and inhibitory postsynaptic potentials. The notebook compares spatial and temporal summation, threshold crossing, and the effect of inhibitory timing on firing.

## Model

The membrane capacitance is 100 pF, the leak conductance is 10 nS, and the resting potential is -70 mV. Excitatory and inhibitory synapses have peak conductances of 1 and 2 nS, with time constants of 5 and 10 ms, respectively. I integrate the membrane equation with an exponential update using midpoint conductances and a time step of 0.05 ms.

$$C_m\dot V=g_L(E_L-V)+g_E(t)(E_E-V)+g_I(t)(E_I-V).$$

## Results

| Quantity | Value |
| --- | ---: |
| Single EPSP amplitude | 3.725 mV |
| Single IPSP amplitude | -1.316 mV |
| Minimum simultaneous excitatory events for firing | 5 |
| Critical interval for the five-event train | 2.592 ms |
| Coincident pure-shunt reduction | 7.697% |

Spatial summation becomes sublinear as the excitatory driving force decreases. Pure shunting inhibition increases the total membrane conductance without shifting the resting voltage, thereby attenuating the depolarization produced by excitatory input.

![Isolated excitatory and inhibitory postsynaptic potentials](Figures/01_Isolated_PSPs.png)

![Spatial and temporal summation](Figures/02_Summation_and_Threshold.png)

![Timing of inhibition](Figures/03_Inhibitory_Timing.png)

![Shunting mechanism](Figures/04_Shunting_Mechanism.png)

![Firing probability under input jitter](Figures/05_Firing_Probability.png)

![Numerical convergence](Figures/06_Numerical_Convergence.png)

The passive voltage solution is compared with SciPy's DOP853 integrator. At a step size of 0.05 ms, the maximum absolute voltage error is approximately 0.000044 mV.

## Running the notebook

Open [03 - EPSP/IPSP Synaptic Integration](Notebooks/03-EPSP%20IPSP%20Synaptic%20Integration.ipynb) in Jupyter or Google Colab and run the cells in order. For a local environment, install the dependencies with `pip install -r requirements.txt`. The notebook contains all model functions and numerical checks.

The figure files are available in PNG, PDF and SVG formats. The [Results](Results) directory contains the numerical tables and membrane trajectories. To reconstruct the trajectory archive from its three parts, run `python Code/restore_trajectories.py` from this project directory.

### Limitations

The isopotential compartment treats spatial summation as coincident synaptic activation and omits dendritic cable attenuation. Spike detection and refractory release are restricted to the integration grid, while firing probabilities depend on the specified Gaussian input jitter.
