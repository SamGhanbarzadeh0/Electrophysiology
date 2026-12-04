# Temperature Dependent Excitability

## Background and objective

The voltage dependence of sodium and potassium conductance determines the timing and amplitude of an action potential. Temperature affects the rate at which the channel gates approach equilibrium, so its influence on excitability cannot be inferred from the equilibrium activation curves alone. This study uses the Hodgkin-Huxley equations to examine membrane excitation, refractoriness and axonal conduction over five temperatures. A modified cable is then used to investigate the loss of transmission under an increased electrical load.

## Model and numerical methods

The membrane current balance is

$$
C_m\frac{dV}{dt}=I_{\mathrm{ext}}-\bar g_{\mathrm{Na}}m^3h(V-E_{\mathrm{Na}})-\bar g_{\mathrm{K}}n^4(V-E_{\mathrm{K}})-g_L(V-E_L).
$$

For each gating variable $z\in\{m,h,n\}$,

$$
\frac{dz}{dt}=\phi(T)[\alpha_z(V)(1-z)-\beta_z(V)z],\qquad \phi(T)=3^{(T-6.3)/10}.
$$

The reference temperature is 6.3 °C. The rate multiplier is common to activation and inactivation, which preserves the steady-state value of each gate at a given voltage while reducing its time constant. Membrane capacitance, maximal conductances and reversal potentials retain their reference values.

| Parameter | Value |
|---|---:|
| Membrane capacitance | 1 µF/cm² |
| Maximal sodium conductance | 120 mS/cm² |
| Maximal potassium conductance | 36 mS/cm² |
| Leak conductance | 0.3 mS/cm² |
| Sodium reversal potential | 50 mV |
| Potassium reversal potential | -77 mV |
| Leak reversal potential | -54.4 mV |
| Q10 | 3 |
| Membrane time step | 0.001 ms |
| Cable length | 4 cm |
| Compartment width | 0.025 cm |
| Cable time step | 0.005 ms |

The initial state is the resting equilibrium, approximately -65.00 mV. The membrane equations are integrated by fourth-order Runge-Kutta. For the cable, the spatial operator is discretized by central differences with sealed ends. Each step consists of two explicit midpoint diffusion half-steps surrounding an exponential-midpoint reaction step. The complete parameter set is recorded in [parameters.csv](../Results/parameters.csv).

An event is identified by an upward crossing of -20 mV for which the inward sodium current exceeds the applied current. Zero crossings are counted separately. This distinction is necessary because, at elevated temperatures, some detected responses have negative peaks. The half-amplitude width is measured relative to the resting potential.

## Membrane excitation and response morphology

The current threshold is estimated for both a 100 ms step and a 0.2 ms pulse using a coarse search followed by bisection. To distinguish the effect of temperature from that of relative stimulus strength, the response is examined under fixed currents and under a current equal to 1.25 times the threshold at each temperature.

![Membrane excitation and threshold](../Figures/01_Membrane_Excitability.png)

*Figure 1. Membrane responses at threshold-relative and fixed current, current thresholds under two crossing criteria, and the temperature dependence of the gating-rate multiplier.*

The resting state remains approximately constant as the gates accelerate. However, the 100 ms threshold rises from 2.241 to 179.785 µA/cm² between 6.3 and 42 °C. At a fixed current of 10 µA/cm², seven events are detected at 6.3 °C and none at the other four temperatures.

| T (°C) | Step threshold (µA/cm²) | Pulse threshold (µA/cm²) | Peak (mV) | Amplitude (mV) | FWHM (ms) |
|---:|---:|---:|---:|---:|---:|
| 6.3 | 2.241 | 32.670 | 37.138 | 102.138 | 1.4283 |
| 27 | 12.477 | 47.786 | -3.102 | 61.898 | 0.2633 |
| 32 | 26.801 | 61.943 | -12.421 | 52.579 | 0.2205 |
| 37 | 71.429 | 97.932 | -15.113 | 49.887 | 0.1746 |
| 42 | 179.785 | 179.785 | -15.657 | 49.342 | 0.1545 |

The last three columns describe the response at 1.25 times the step threshold. The corresponding measurements and event counts are available in [membrane_features.csv](../Results/membrane_features.csv).

![Response morphology and firing rate](../Figures/02_Spike_Morphology_and_Firing.png)

*Figure 2. First-response peak, rest-to-peak amplitude, half-amplitude duration and current-firing curves.*

The narrowing of the response is consistent with the shortened gating time constants. Faster potassium activation and sodium inactivation compete with sodium activation, which also helps explain the higher current threshold. The rate plotted in panel D is the event count divided by 0.1 s. A single onset event therefore contributes 10 Hz to the window-average rate; it does not establish sustained firing. The full current sweep and measurements at selected currents are given in [current_sweep.csv](../Results/current_sweep.csv) and [fixed_current.csv](../Results/fixed_current.csv).

## Paired-pulse recovery

The first 0.2 ms pulse has an amplitude of 1.25 times the single-pulse threshold. The second has an amplitude of 1, 1.5 or 2 times that threshold. Pulse onset intervals are searched at 0.1 ms increments and refined to 0.01 ms near the earliest successful second response. The recovery delay is referenced to the first detected event rather than to the first pulse onset.

![Paired-pulse recovery](../Figures/03_Refractory_Recovery.png)

*Figure 3. Minimum recovery delay for three second-pulse amplitudes and the corresponding success pattern at twice the pulse threshold.*

| T (°C) | Delay at 1× (ms) | Delay at 1.5× (ms) | Delay at 2× (ms) |
|---:|---:|---:|---:|
| 6.3 | 14.979 | 12.469 | 11.099 |
| 27 | 2.627 | 1.477 | 1.067 |
| 32 | 1.915 | 0.795 | 0.595 |
| 37 | 1.010 | 0.480 | 0.360 |
| 42 | 7.426 | 0.346 | 0.306 |

Increasing the second-pulse amplitude reduces the recovery delay at each temperature. At twice threshold, the measured delay decreases by more than an order of magnitude from 6.3 to 42 °C. The rise at 42 °C for the weakest second pulse demonstrates the importance of the residual membrane state when the stimulus is close to threshold. The distinction between onset separation and recovery delay is retained in [refractory_summary.csv](../Results/refractory_summary.csv); the individual 2,460 trials are in [refractory_trials.csv](../Results/refractory_trials.csv).

## Axonal propagation

The cable equation is

$$
C(x)\frac{\partial V}{\partial t}=\kappa\frac{\partial^2 V}{\partial x^2}-I_{\mathrm{ion}}+I_{\mathrm{ext}},
\qquad \kappa=\frac{1000a}{2R_i}.
$$

A 200 µA/cm² current pulse of 0.5 ms is applied to the proximal 0.2 cm of the 4 cm cable. The coefficient $\kappa=0.03$ mS corresponds to a diffusion coefficient of 0.03 cm²/ms at unit capacitance density. The arrival times of the -20 mV wavefront between 1 and 3 cm are fitted against distance to estimate velocity.

![Axonal propagation](../Figures/04_Axonal_Propagation.png)

*Figure 4. Spatiotemporal membrane voltage at the five temperatures, wavefront arrival times and estimated conduction velocity.*

| T (°C) | Distal peak (mV) | Velocity (m/s) | Distal propagation |
|---:|---:|---:|:---|
| 6.3 | 37.950 | 3.670 | Passed |
| 27 | 6.559 | 6.724 | Passed |
| 32 | -12.067 | 6.674 | Passed |
| 37 | -65.000 | — | Failed |
| 42 | -65.000 | — | Failed |

The conduction velocity initially increases as the channel kinetics accelerate. At 32 °C, a wave still crosses the arrival criterion throughout the distal region, although the distal peak is below zero. At 37 and 42 °C, the prescribed pulse fails to produce distal propagation. The associated values and regression coefficients are recorded in [cable_propagation.csv](../Results/cable_propagation.csv). Failed waves have undefined velocity.

## Temperature-sensitive conduction block

A segment extending from 1.5 to 1.8 cm is assigned increased membrane capacitance and leak. Its leak reversal is adjusted to preserve the resting equilibrium. The load is varied at 27 and 28 °C to locate a marginal transmission regime, after which the temperature is varied from 26 to 29 °C at increments of 0.25 °C.

![Spatial propagation and thermal sensitivity](../Figures/05_Conduction_and_Thermal_Block.png)

*Figure 5. Spatial profiles of peak voltage and wavefront arrival; distal voltage and conduction classification for homogeneous and loaded cables.*

The selected segment has 2.4 times the reference capacitance and twice the leak conductance. At 27 °C, both homogeneous and loaded cables transmit the stimulus to the distal region. Raising the temperature to 28 °C prevents transmission in the loaded cable while leaving the homogeneous cable conductive. The distal peak in the loaded cable decreases from 6.556 to -64.996 mV.

![Reduced model of thermal conduction block](../Figures/06_Uhthoff_Analogue.png)

*Figure 6. Comparison of homogeneous and loaded cables at 27 and 28 °C. The marked segment identifies the region of increased electrical load.*

The contrast between the two cables illustrates how a local increase in electrical load can reduce the margin for successful propagation. The 2.4-fold load was selected from the simulated load sweep rather than measured experimentally. The [lesion_load_sweep.csv](../Results/lesion_load_sweep.csv) and [thermal_block.csv](../Results/thermal_block.csv) files retain the complete load and temperature experiments.

## Numerical accuracy

A DOP853 integration of the membrane equations provides a reference for the fixed-step method. At the main step of 0.001 ms, the largest voltage discrepancy over the five reference comparisons is 1.392 × 10⁻⁶ mV. The cable is also compared with a method-of-lines solution, a halved time step, and a refined spatial grid. For the three conducting temperatures, the largest arrival-time discrepancy relative to the method-of-lines solution is 0.0104 ms. Propagation classification agrees across the numerical methods at all five temperatures.

![Numerical comparisons and load sensitivity](../Figures/07_Numerical_Validation.png)

*Figure 7. Membrane voltage error relative to DOP853, conduction velocity under grid refinement, and the dependence of distal peak voltage on the local capacitive load.*

| Temperature (°C) | Main velocity (m/s) | Fine-grid velocity (m/s) |
|---:|---:|---:|
| 6.3 | 3.670 | 3.676 |
| 27 | 6.724 | 6.799 |
| 32 | 6.674 | 6.825 |

The homogeneous and loaded cables at 27 and 28 °C retain their respective conduction classifications under refinement and comparison with the method-of-lines reference. The complete comparisons are available in [membrane_validation.csv](../Results/membrane_validation.csv), [cable_validation.csv](../Results/cable_validation.csv) and [lesion_validation.csv](../Results/lesion_validation.csv). All 62 checks in [validation.csv](../Results/validation.csv) passed in the archived run.

## Discussion and limitations

The simulations show that thermal acceleration of the Hodgkin-Huxley rate constants changes both the temporal structure of the membrane response and the capacity of an axon to conduct it. The shortest recovery times occur at the higher temperatures when the second pulse is sufficiently strong, while the conduction velocity is nonmonotonic over the temperatures examined. A reduced model of increased capacitive and conductive load illustrates a temperature-dependent loss of transmission.

The extrapolation of a common Q10 factor from squid axon kinetics is a modeling assumption. The finite stimulus determines the measured thresholds and paired-pulse recovery delays. Likewise, the local load is an illustrative representation of impaired insulation, not an anatomical model of a myelinated mammalian axon. These simulations therefore address mechanisms of temperature-dependent excitation and transmission, without estimating a clinical threshold for multiple sclerosis.

## Supplementary data

All tabulated values in the text are rounded for presentation. The original precision is retained in the CSV files.

| File | Rows | Contents |
|---|---:|---|
| [parameters.csv](../Results/parameters.csv) | 20 | Physical and numerical parameters |
| [current_sweep.csv](../Results/current_sweep.csv) | 505 | Current-firing curves at five temperatures |
| [fixed_current.csv](../Results/fixed_current.csv) | 25 | Response features under fixed currents |
| [membrane_features.csv](../Results/membrane_features.csv) | 5 | Thresholds and relative-drive response features |
| [refractory_trials.csv](../Results/refractory_trials.csv) | 2460 | Individual paired-pulse trials |
| [refractory_summary.csv](../Results/refractory_summary.csv) | 15 | Recovery delays and onset intervals |
| [cable_propagation.csv](../Results/cable_propagation.csv) | 5 | Wavefront propagation measurements |
| [lesion_load_sweep.csv](../Results/lesion_load_sweep.csv) | 18 | Capacitive load sensitivity |
| [thermal_block.csv](../Results/thermal_block.csv) | 26 | Temperature sweep in both cables |
| [membrane_validation.csv](../Results/membrane_validation.csv) | 15 | Fixed-step and DOP853 comparisons |
| [cable_validation.csv](../Results/cable_validation.csv) | 5 | Reference solution and grid refinement |
| [lesion_validation.csv](../Results/lesion_validation.csv) | 4 | Transmission classification under refinement |
| [validation.csv](../Results/validation.csv) | 62 | Numerical checks and outcomes |

The [Figures](../Figures/) directory contains the seven figures above in PNG, PDF and SVG. The [Results](../Results/) directory also contains the trajectory archive in six binary parts and [run_metadata.json](../Results/run_metadata.json). Instructions for reconstructing the archive are in the [project README](../README.md#files-and-execution).

## References

1. Hodgkin, A. L., & Huxley, A. F. (1952). A quantitative description of membrane current and its application to conduction and excitation in nerve. *Journal of Physiology*, 117(4), 500-544. https://doi.org/10.1113/jphysiol.1952.sp004764
2. FitzHugh, R. (1966). Theoretical effect of temperature on threshold in the Hodgkin-Huxley nerve model. *Journal of General Physiology*, 49(5), 989-1005. https://doi.org/10.1085/jgp.49.5.989
3. Davis, S. L., Wilson, T. E., White, A. T., & Frohman, E. M. (2010). Thermoregulation in multiple sclerosis. *Journal of Applied Physiology*, 109(5), 1531-1537. https://doi.org/10.1152/japplphysiol.00460.2010
