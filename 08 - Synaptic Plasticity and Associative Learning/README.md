# Synaptic Plasticity and Associative Learning

I use a two-neuron model to study how an excitatory synapse acquires, loses, and recovers a conditioned response. The notebook compares bounded Hebbian potentiation [1, 2], a bidirectional rate rule with a fixed modification threshold [3, 4], and a reduced calcium-dependent induction model [5, 6].

[Executed notebook](Notebooks/08-Hebbian-Learning-and-Associative-Conditioning.ipynb)

## Results

### Hebbian conditioning

#### Stimulus timing

![Stimulus timing](Figures/01_Experimental_Protocol.png)

The conditioned stimulus (CS) and unconditioned stimulus (US) each last 200 ms. Their inputs overlap for 150 ms in the paired protocol, whereas the unpaired US begins 1 s after CS onset.

#### Firing-rate dynamics

![Firing-rate dynamics](Figures/02_Rate_Dynamics.png)

The first and last training trials show how synaptic potentiation changes the postsynaptic rate. The unpaired rate trajectories change very little over 200 trials.

#### Hebbian learning

![Hebbian learning](Figures/03_Learning_Trajectories.png)

The paired synaptic weight increases from 0.100 to 0.9524, crossing the finite-pulse threshold after trial 98. The coactivity integral accounts for the change in logit weight.

#### Conditioned response

![Conditioned response](Figures/04_Conditioning_Probes.png)

The CS alone elicits a postsynaptic peak of 3.798 Hz after paired training. The unpaired and frozen-weight controls retain their initial zero response.

#### Activity correlations

![Activity correlations](Figures/05_Activity_Correlation.png)

At 20 ms resolution, the paired rate correlation is 0.854 and the mean synthetic spike-count correlation is 0.127. The rate correlation increases by only 0.0054 from early to late training relative to the frozen-weight control.

#### Stimulus lag and learning rate

![Stimulus lag and learning rate](Figures/06_Parameter_Sensitivity.png)

The final weight and CS-only peak are evaluated across eight onset lags and five learning rates. Shorter lags generally favor conditioning because the rate trajectories overlap for longer.

### Bidirectional plasticity

#### Bidirectional induction

![Bidirectional induction](Figures/07_Bidirectional_Plasticity_Rule.png)

A fixed postsynaptic modification threshold of 5 Hz separates depression from potentiation in the signed rate rule [3, 4]. Both contributions are integrated during stimulation.

#### Acquisition, depression, and reacquisition

![Acquisition, depression, and reacquisition](Figures/08_LTP_LTD_Reacquisition.png)

After 200 paired trials, weak stimulation lowers the bidirectional weight from 0.9740 to 0.1487 over 1,500 trials. A further 200 paired trials restore it to 0.9917. The monotone Hebbian, frozen-weight, and rest controls distinguish the effect of the signed learning rule.

#### Response after depression

![Response after depression](Figures/09_LTD_Conditioned_Response.png)

The CS-only peak falls from 3.994 Hz to zero during depression and returns to 4.155 Hz after reacquisition. Each probe uses a fixed weight and starts with zero firing rates.

#### Modification threshold and weak input

![Modification threshold and weak input](Figures/10_LTD_Parameter_Sensitivity.png)

The final weight and CS response depend on both the modification threshold and the weak US amplitude. At the 5 Hz threshold, a weak US of 6 Hz leaves a partial conditioned response, while 7 Hz produces net potentiation.

### Calcium-dependent plasticity

#### Calcium thresholds

![Calcium thresholds](Figures/11_Calcium_Thresholds.png)

An exponential calcium transient can cross the depression threshold alone or both induction thresholds. The analytical exposure curves follow Graupner and Brunel [6], with equilibrium weight calculated from the exposure-weighted induction rates.

#### Spike-pair timing

![Spike-pair timing](Figures/12_Calcium_Pairing_Window.png)

For the 60-pair protocol, the largest depression occurs at a post-minus-pre lag of -24 ms and the largest potentiation at +6 ms. The delayed presynaptic and postsynaptic calcium transients determine how long each induction pathway is active [5, 6].

#### Comparison of the three plasticity rules

![Comparison of the three plasticity rules](Figures/13_Calcium_Conditioning_Comparison.png)

Under the same conditioning sequence, the median calcium-dependent weight reaches 0.5404, decreases to 0.4987, and recovers to 0.5431. The median CS-only peaks are 0.167, 0, and 0.188 Hz, considerably smaller than in the bidirectional rate model. The shaded band spans the 10th-90th percentiles across 12 realizations.

#### Calcium source controls

![Calcium source controls](Figures/14_Calcium_Source_Controls.png)

Removing either calcium source eliminates the lag dependence of the pairing window in this additive transient model. These controls isolate the contribution of temporal overlap to calcium-dependent induction.

## Numerical accuracy and reproduction

The notebook compares RK4 with analytical solutions and DOP853, and checks convergence, weight bounds, induction signs, and the event-based calcium solver. All 98 numerical checks pass (33 Hebbian, 41 bidirectional, and 24 calcium).

Install the dependencies with `pip install -r requirements.txt`, then run the notebook in Jupyter or Google Colab. The [Results](Results) directory contains the numerical tables and simulation parameters; the trajectory archives are generated during execution. PDF and SVG versions of the figures are in [Figures](Figures).

## Limitations

The rate models use phenomenological synaptic rules and omit homeostatic regulation and metaplasticity. The calcium model retains the induction component of Graupner and Brunel [6] with the DP parameter set, omitting the resting double-well term, synaptic noise, and explicit receptor conductances. Rate trajectories are generated at the starting weight of each trial. These simulations examine synaptic mechanisms under illustrative conditioning protocols; the parameters governing conditioning have no independent experimental calibration.

## References

1. Gerstner, W., & Kistler, W. M. (2002). Mathematical formulations of Hebbian learning. *Biological Cybernetics*, 87(5-6), 404-415. https://doi.org/10.1007/s00422-002-0353-y
2. Gerstner, W., & Kistler, W. M. (2002). *Spiking Neuron Models: Single Neurons, Populations, Plasticity*. Cambridge University Press. [Rate-based Hebbian learning](https://lcnwww.epfl.ch/gerstner/SPNM/node72.html).
3. Cooper, L. N., & Bear, M. F. (2012). The BCM theory of synapse modification at 30: interaction of theory with experiment. *Nature Reviews Neuroscience*, 13, 798-810. https://doi.org/10.1038/nrn3353
4. Dudek, S. M., & Bear, M. F. (1993). Bidirectional long-term modification of synaptic effectiveness in the adult and immature hippocampus. *Journal of Neuroscience*, 13(7), 2910-2918. https://doi.org/10.1523/JNEUROSCI.13-07-02910.1993
5. Shouval, H. Z., Bear, M. F., & Cooper, L. N. (2002). A unified model of NMDA receptor-dependent bidirectional synaptic plasticity. *Proceedings of the National Academy of Sciences*, 99(16), 10831-10836. https://doi.org/10.1073/pnas.152343099
6. Graupner, M., & Brunel, N. (2012). Calcium-based plasticity model explains sensitivity of synaptic changes to spike pattern, rate, and dendritic location. *Proceedings of the National Academy of Sciences*, 109(10), 3991-3996. https://doi.org/10.1073/pnas.1109359109. [Corrected supplementary information](https://biomedicale.u-paris.fr/~mgraupe/files/graupnerPNAS2012_SI_corrected.pdf).
