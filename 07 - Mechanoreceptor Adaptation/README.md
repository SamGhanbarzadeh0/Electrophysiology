# Mechanoreceptor Adaptation

Four adaptive leaky integrate-and-fire neurons represent SA-I, SA-II, RA-I, and Pacinian afferents. I use receptor-specific mechanical filters and spike-triggered adaptation to examine how these afferents encode sustained indentation and vibration.

[Open the executed notebook](Notebooks/07-Mechanoreceptor-Adaptation.ipynb)

## Results

### Mechanical transduction

![Mechanical transduction](Figures/01_Mechanical_Transduction.png)

The frequency responses of the mechanical filters and the corresponding dynamic gains before rectification show how each receptor model weights changes in displacement.

### Indentation depth

![Indentation depth](Figures/02_Indentation_Response.png)

Initial and sustained firing rates across indentation depths. At 1 mm, SA-I and SA-II retain late rates of 142 and 138 Hz, while RA and PC become silent during the hold.

### Ramp-and-hold responses

![Ramp-and-hold responses](Figures/03_Ramp_and_Hold.png)

Displacement, equivalent voltage drive, and membrane potential during a 100 ms ramp and a 2 s hold. SA receptors continue firing during the hold; RA responds mainly to the transitions.

### Step adaptation

![Step adaptation](Figures/04_Step_Adaptation.png)

Spike timing and normalized adaptation conductance following a step in indentation. The raster shows the distinction between sustained and transient discharge.

### Adaptation time constants

![Adaptation time constants](Figures/05_Adaptation_Time_Constants.png)

Exponential fits to inverse interspike intervals give effective rate-decay constants of 142.3 ms for SA-I and 493.1 ms for SA-II. The transient RA and PC responses contain too few suitable intervals for this fit.

### Vibration tuning

![Vibration tuning](Figures/06_Vibration_Tuning.png)

At 0.1 mm amplitude, RA reaches 32 Hz at a stimulus frequency of 20 Hz, and PC reaches 125 Hz at 250 Hz. Vector strength and cycle occupancy describe the timing of spikes relative to the vibration.

### Membrane responses to vibration

![Membrane responses to vibration](Figures/07_Vibration_Waveforms.png)

Membrane potential traces show how spike timing changes with receptor class and vibration frequency.

### Amplitude and frequency

![Amplitude and frequency](Figures/08_Amplitude_Frequency_Maps.png)

Firing-rate maps across 0.025-0.2 mm vibration amplitudes and the sampled frequencies. Each receptor has its own color scale.

### Mechanical and electrical adaptation

![Mechanical and electrical adaptation](Figures/09_Adaptation_Ablation.png)

Removing spike-triggered adaptation or replacing receptor-specific transduction with a common static gain separates the contributions of mechanical filtering and membrane feedback.

### Transduction parameters

![Transduction parameters](Figures/10_Transduction_Sensitivity.png)

Changing the dynamic gain or mechanical corner frequencies by 20% in either direction shifts the tuning curves. The sampled preferred frequencies remain within 10-20 Hz for RA and 200-250 Hz for PC.

### Ramp duration and static gain

![Ramp duration and static gain](Figures/11_Ramp_and_Static_Gain_Sensitivity.png)

The PC model produces two spikes at each transition for 2 and 5 ms ramps, one for 10 ms, and none for ramps of 20 ms or longer. Static gain controls the late firing rate of the SA models.

### Indentation bias during vibration

![Indentation bias during vibration](Figures/12_Vibration_Bias_Controls.png)

Responses to vibration are compared with constant indentation and constant mean equivalent drive. These comparisons help account for the tonic input associated with the indentation bias in SA receptors.

### Time-step convergence

![Time-step convergence](Figures/13_Numerical_Validation.png)

Firing rates at time steps of 0.025, 0.0125, and 0.00625 ms. The shorter reference protocols also give matching spike counts with SciPy's DOP853 solver.

The [Figures](Figures) directory contains PNG, PDF, and SVG versions of each figure. Numerical results and simulation parameters are in [Results](Results).

## Running the notebook

Install dependencies with `pip install -r requirements.txt` and run the notebook in Jupyter or Google Colab.

## Limitations

The mechanical filters and transduction gains are illustrative parameters. The model omits spatial skin mechanics and has not been fitted to human afferent recordings; the absolute firing rates and tuning peaks depend on stimulus amplitude and the selected gains.
