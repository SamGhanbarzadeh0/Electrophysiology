# Network Dynamics and Epilepsy

I use a conductance-based adaptive exponential integrate-and-fire (AdEx) network of 800 excitatory and 200 inhibitory neurons to study how synaptic inhibition, adaptation, and preparation history shape collective firing [1, 2]. Six random graph realizations (seeds 42-47) provide the basis for comparing stimulation protocols and the persistence of asynchronous spiking (AS) and synchronous bursting (SB).

[Executed notebook](Notebooks/09-Network-Dynamics-and-Epilepsy.ipynb) | [Numerical results](Results) | [Figures](Figures)

## Network model

The network uses a connection probability of 0.1, an excitatory conductance of 0.4 nS, and a synaptic decay time of 2.728 ms. The primary integration step is 0.1 ms, with additional tests at 0.05 and 0.025 ms. The membrane and adaptation equations are

$$
C_m\frac{dV_i}{dt}=-g_L(V_i-E_L)+g_L\Delta_T\exp\left(\frac{V_i-V_T}{\Delta_T}\right)-w_i+I_i+G_{E,i}(E_E-V_i)+G_{I,i}(E_I-V_i),
$$

$$
\tau_w\frac{dw_i}{dt}=a_i(V_i-E_L)-w_i.
$$

A spike resets the membrane potential and increases adaptation by 70 pA. The population analyses combine phase order, ISI variability, firing rate, and the active fraction. Parameters are listed in [parameters.csv](Results/parameters.csv).

## Results

### Excitation, inhibition, and firing regimes

#### Excitation-inhibition balance

![Excitation-inhibition balance](Figures/01_EI_Balance.svg)

The 42-condition sweep varies external current and inhibitory conductance. At 440 pA, increasing the conductance ratio from 1 to 6 reduces mean phase order from 0.927 to 0.196 and ISI CV from 1.706 to 0.041. All neurons remain active.

#### Network firing patterns

![Network firing patterns](Figures/02_Network_Firing_Patterns.svg)

Raster plots, population rates, and phase order distinguish synchronous bursting, synchronous spiking, and asynchronous spiking. High phase order alone cannot separate regular synchronous firing from bursting.

#### History-dependent regimes

![History-dependent regimes](Figures/03_History_Dependent_Regimes.svg)

At 440 pA and a conductance ratio of 2.76, seed 42 reaches late phase orders of 0.148 and 0.847 after two preparation histories, with rates of 11.630 and 11.972 Hz. Seed 46 gives a similar separation (0.046 and 0.867).

#### Persistence and time-step sensitivity

![Persistence and time-step sensitivity](Figures/04_Persistence_and_Time_Step.svg)

The two prepared regimes on seeds 42 and 46 persist across five observation windows in 20-s continuations. Independent preparation of seed 42 at 0.05 ms fails to reproduce the pair at the tested common ratios.

### Current pulses

#### Pulse-induced bursting

![Pulse-induced bursting](Figures/05_Pulse_Induction.svg)

For all-neuron positive stimulation, the lowest tested successful induction amplitudes are 150 pA for 100 ms and 100 pA for 500 and 1,000 ms. The tested 10% and 50% target fractions yield no successful positive induction.

#### Pulse-induced suppression

![Pulse-induced suppression](Figures/06_Pulse_Suppression.svg)

The suppression sweep measures whether a transient pulse moves the bursting preparation into persistent asynchronous firing. Recovery requires both low phase order and continued activity.

#### Long-pulse follow-up

![Long-pulse follow-up](Figures/07_Long_Pulse_Followup.svg)

Selected induction and suppression conditions are followed after stimulation at 0.1 and 0.05 ms. Each selected direction meets its target regime in all four late windows at both steps.

#### Pulse timing and target fraction

![Pulse timing and target fraction](Figures/08_Pulse_Timing_and_Targets.svg)

Repeating stimulation with different onset times and target masks yields 10/10 inductions and 7/18 suppressions. The outcomes depend on the initial regime and the stimulated population.

### Numerical accuracy and state dependence

#### Single-cell accuracy and conductance dynamics

![Single-cell accuracy and conductance dynamics](Figures/09_Numerical_Validation_and_Conductance.svg)

The analytical equilibrium saddle-node current is 220.003 pA. Across 500-ms single-cell simulations, spike counts match DOP853 in all 12 current-step combinations. Maximum spike-time errors are 0.339, 0.175, and 0.089 ms at 0.1, 0.05, and 0.025 ms.

#### Refined conductance scan

![Refined conductance scan](Figures/10_Refined_Coexistence.svg)

A finer conductance-ratio sweep localizes the region where different preparation histories produce asynchronous and bursting regimes over the observation window.

#### Hysteresis

![Hysteresis](Figures/11_Hysteresis.svg)

Doubling dwell time from 3 to 6 s reduces the integrated hysteresis gap from 0.575 to 0.136 on seed 42 and from 0.767 to 0.404 on seed 43. Slow transients contribute to the separation between the two sweep directions.

#### Long-state persistence

![Long-state persistence](Figures/12_Long_State_Persistence.svg)

Extended continuations track firing rate and phase order across successive windows. Their finite duration bounds the interpretation of coexistence.

#### Adaptation and state interventions

![Adaptation and state interventions](Figures/13_Adaptation_and_State_Interventions.svg)

Replacing adaptation currents raises mean late phase order from 0.097 to 0.709 in the AS-to-SB direction; permuted replacement gives 0.695, while a mean-only shift produces no switches. Complete state replacement reproduces both donor regimes on the two tested graphs.

#### Finite-time basin slice

![Finite-time basin slice](Figures/14_Finite_Time_Basin_Slice.svg)

Of 24 sampled interpolation pairs per graph, 12 reach SB on each graph. AS occurs in 11/24 cases on seed 42 and 1/24 on seed 46. The remaining states reach other regimes within 6 s.

### Spectra and feedback

#### Population spectra

![Population spectra](Figures/15_Population_Spectra.svg)

Persistent SB preparations have dominant frequencies of 6 Hz, peak intervals near 170 ms, and participation above 99.8%. The AS preparations have dominant frequencies of 11.5 Hz and roughly 69% participation.

#### Population-specific stimulation

![Population-specific stimulation](Figures/16_Population_Specific_Stimulation.svg)

At 5 nC, positive excitatory and mixed stimulation each recover AS in 3/3 reference trials. Across evaluation graphs, positive excitatory and negative inhibitory pulses each recover in 2/9 trials.

#### Fixed-threshold feedback

![Fixed-threshold feedback](Figures/17_Feedback_Policy_Comparison.svg)

The controller selected on the reference graph achieves 0/9 persistent recoveries on sham-eligible held-out trials. The matched low-dose pulse and feedback both deliver 2.5 nC.

#### Feedback trigger

![Feedback trigger](Figures/18_Feedback_Trigger.svg)

The threshold trigger activates at the first admissible time, leaving little variation in timing across the tested initial offsets.

### Graph-specific calibration and control

#### Graph-specific operating points

![Graph-specific operating points](Figures/19_Graph_Specific_Operating_Points.svg)

Calibrating the conductance ratio separately increases the number of graphs with AS/SB coexistence from two to four at 0.1 ms. Independent preparation at 0.05 ms reproduces both labels on one of those four.

#### Phase-triggered control

![Phase-triggered control](Figures/20_Phase_Control_Comparison.svg)

After graph-specific calibration, phase-triggered pulses recover AS in 9/12 trials, versus 4/12 for dose-matched fixed stimulation. Outside the reference graph, feedback recovers in 6/9 trials. Both active policies deliver 5 nC on average.

#### Paired control trajectories

![Paired control trajectories](Figures/21_Phase_Control_Trajectories.svg)

The four paired trajectories show how fixed and phase-triggered pulses affect the time course of population activity. Recovery depends on the graph and the selected operating point.

#### Two-parameter calibration and refined control

![Two-parameter calibration and refined control](Figures/22_Refined_Control_Comparison.svg)

A subsequent search over drive and conductance ratio finds AS/SB coexistence on all six graphs at 0.1 ms. In 20 non-reference paired trials, feedback recovers in 14 and dose-matched fixed stimulation in 12. Same-state continuation at finer steps retains both regimes in 9/12 graph-step combinations; independent preparation does so in 2/12.

#### Pulse selection on seed 45

![Pulse selection on seed 45](Figures/23_Seed45_Control.svg)

The selected pulse delivers +150 pA to 200 inhibitory neurons for 170 ms (5.1 nC). Feedback recovers AS in 5/8 paired trials and dose-matched fixed stimulation in 6/8. Mean late phase order is 0.305, 0.322, and 0.776 for feedback, fixed stimulation, and sham, respectively.

### Paired recovery

| Experiment | Phase feedback | Dose-matched fixed |
|---|---:|---:|
| Initial graph-calibrated experiment, all eligible trials | 9/12 | 4/12 |
| Refined experiment, non-reference graphs | 14/20 | 12/20 |
| Seed 45 follow-up | 5/8 | 6/8 |

The 20 refined pairs include 11 recoveries under both policies, three under feedback alone, one under fixed stimulation alone, and five under neither policy. The seed 45 experiment gives three recoveries under both, two under feedback alone, and three under fixed stimulation alone. The two timing strategies use the same charge within each experiment. These results leave the phase-timing advantage dependent on graph and operating point.

## Numerical results and reproduction

All 669 numerical checks pass. The saved tables include the original parameter sweeps, trial-level metrics, the paired recovery analysis, and the finer-step tests.

| Data | Files |
|---|---|
| Single-cell and network sweeps | [Single-cell validation](Results/single_cell_validation.csv), [E/I balance](Results/ei_balance.csv), [history scan](Results/history_scan.csv), [persistence and step sensitivity](Results/persistence_and_step_sensitivity.csv) |
| Pulse experiments | [Pulse sweep](Results/pulse_sweep.csv), [induction thresholds](Results/induction_thresholds.csv), [timing and targets](Results/pulse_target_timing_sensitivity.csv), [long-pulse validation](Results/long_pulse_validation.csv) |
| State dependence | [Coexistence](Results/refined_coexistence.csv), [hysteresis](Results/hysteresis_sweeps.csv), [persistence](Results/long_state_persistence.csv), [adaptation interventions](Results/state_component_interventions.csv), [basin samples](Results/finite_time_basin_samples.csv) |
| Population analysis and feedback | [Spectra](Results/population_spectral_metrics.csv), [population-specific stimulation](Results/population_specific_stimulation.csv), [feedback trials](Results/feedback_policy_trials.csv), [feedback criteria](Results/scientific_criteria.csv) |
| Graph-specific phase control | [Operating-point scan](Results/graph_operating_point_scan.csv), [phase trials](Results/phase_policy_trials.csv), [phase criteria](Results/phase_control_criteria.csv) |
| Refined graph calibration | [All calibration tables and states](Results/graph_calibration), [step sensitivity](Results/graph_calibration/refined_step_sensitivity.csv), [control by graph](Results/graph_calibration/refined_control_by_graph.csv) |
| Seed 45 | [Screening, calibration, and paired tests](Results/seed45) |
| Numerical checks | [Validation](Results/validation.csv), [summary](Results/summary.csv), [run metadata](Results/run_metadata.json) |

Install the dependencies with `pip install -r requirements.txt` and run the notebook from top to bottom in Jupyter or Google Colab. The final recorded execution took approximately 119 minutes. The notebook generates the trajectory archive, numerical tables, and PNG, PDF, and SVG figures; the refinement simulations use a local disk cache.

## Limitations

The deterministic network uses random connectivity, homogeneous external drive, idealized current pulses, and finite-window regime definitions. Hysteresis depends on dwell time, and independent preparation at finer integration steps recovers both regimes in only two of 12 graph-step combinations. Seed 45 fails both finer-step preparation tests, so its network-level convergence remains unresolved. The stimulation policies are calibrated separately on each graph and evaluated on repeated offsets, with a small graph cohort. The high-charge all-neuron pulse is a descriptive reference. The adaptation and basin tests sample two graphs and restricted initial-state families. The bursting phenotype has no independent clinical calibration.

## References

1. Brette, R., & Gerstner, W. (2005). Adaptive exponential integrate-and-fire model as an effective description of neural activity. *Journal of Neurophysiology*, 94, 3637-3642. https://doi.org/10.1152/jn.00686.2005
2. Protachevicz, P. R., Borges, F. S., Lameu, E. L., Ji, P., Iarosz, K. C., Kihara, A. H., Caldas, I. L., Szezech, J. D., Jr., Baptista, M. S., Macau, E. E. N., Antonopoulos, C. G., Batista, A. M., & Kurths, J. (2019). Bistable firing pattern in a neural network model. *Frontiers in Computational Neuroscience*, 13, 19. https://doi.org/10.3389/fncom.2019.00019
