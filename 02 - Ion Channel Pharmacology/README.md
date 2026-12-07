# Ion Channel Pharmacology

The Hodgkin-Huxley membrane at 6.3 °C is used to examine how tetrodotoxin (TTX), tetraethylammonium (TEA), lidocaine and 4-aminopyridine (4-AP) affect excitability. I compare concentration-dependent reductions in maximal sodium and potassium conductance with a use-dependent sodium block model, then examine the response to combined blockade.

## Dose-response

![Dose-dependent changes in membrane excitability](Figures/01_Dose_Response.png)

Each condition is evaluated at 33 concentrations from 0.01 to 100 IC50. The table gives the response to a 100 ms, 10 µA/cm² step at one IC50; thresholds use the sodium-supported crossing criterion.

| Condition | Threshold (µA/cm²) | Crossings | Amplitude (mV) |
|:---|---:|---:|---:|
| Control | 2.241 | 7 | 105.265 |
| TTX | 5.363 | 1 | 92.732 |
| TEA | 0.000 | 9 | 99.058 |
| Lidocaine | 5.363 | 1 | 67.405 |
| 4-AP | 0.000 | 9 | 99.058 |
| TTX + TEA | 2.189 | 8 | 96.395 |
| Lidocaine + 4-AP | 2.189 | 1 | 73.027 |

## Conductance and membrane voltage

![Hill conductance curves](Figures/02_Hill_Conductance.png)

The tonic blocked fraction is $B_0=d/(1+d)$, where $d=D/IC_{50}$. TEA and 4-AP have the same normalized response because the model represents potassium current with a single conductance.

![Membrane voltage responses](Figures/03_Voltage_Responses.png)

At one IC50, potassium block produces spontaneous crossings during the exposure period. Sodium block reduces the number of crossings during the current step, and activity-dependent lidocaine further reduces first-response amplitude.

## Use-dependent sodium block

![Frequency-dependent block calibration](Figures/04_Use_Dependence_Calibration.png)

A decaying activation trace with a 200 ms recovery time is incremented at upward 0 mV crossings. The pre-event block multiplier is calibrated to two at 10 Hz and five at 50 Hz.

![Paced responses to tonic and use-dependent lidocaine](Figures/05_Paced_Local_Anesthetic.png)

![Paced dose sensitivity](Figures/06_Paced_Dose_Sensitivity.png)

In the 50 Hz pulse train, 0.25 and 0.5 IC50 use-dependent lidocaine produce 34 and 15 responses out of 50 pulses, respectively. Both concentrations yield 50 responses under tonic-only block.

## Combined block

![TTX and TEA combination surface](Figures/07_Combined_Block.png)

The 18 × 18 concentration grid includes zero-dose controls and matched-dose combinations. The response at one IC50 of both TTX and TEA contains eight crossings during the current step.

## Numerical accuracy

![Fixed-step and adaptive solver comparison](Figures/08_Numerical_Validation.png)

The fixed-step RK4 solution is compared with DOP853 at 0.04, 0.02 and 0.01 ms for six conditions. At the working time step of 0.02 ms, the largest spike-time discrepancy is approximately 0.000711 ms. All 74 numerical checks passed.

### Limitations

The model retains squid-axon kinetics, lumped potassium conductance and illustrative IC50 values. The activity trace is a phenomenological description of sodium-channel block. The finite threshold search may miss narrow firing regions, and window-average crossing rates include isolated onset events. Combined-block responses characterize the membrane equations; molecular drug interactions and clinical dosing require additional models and experimental data.

## Files and execution

- [Notebook](Notebooks/02-Ion%20Channel%20Pharmacology.ipynb): complete simulations and figures.
- [Code](Code/ion_channel_model.py): numerical functions from the notebook.
- [Figures](Figures/): eight figures in PNG, PDF and SVG.
- [Results](Results/): twelve CSV tables, trajectory archive and run parameters. See the [data description](Results/README.md).
- [Tests](Tests/test_ion_channel_model.py): selected tests for the membrane functions.
- [References](References/References.md): literature used in the model.

The notebook runs on a CPU in Google Colab or Jupyter. For local execution from this directory:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s Tests -v
python -m notebook
```

Open the notebook and run the cells in order. Local output is written to `Ion_Channel_Pharmacology_Output/`.

The trajectory archive is stored in consecutive binary parts. To reconstruct it locally:

```bash
python Code/restore_trajectories.py
```
