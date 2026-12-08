# Mechanoreceptor Adaptation

Four adaptive leaky integrate-and-fire neurons represent SA-I, SA-II, RA-I, and Pacinian afferents. The mechanical input combines static indentation with rectified, band-pass-filtered displacement. I compare responses to step indentation, ramp-and-hold stimulation, and sinusoidal vibration.

## Notebook

[Mechanoreceptor Adaptation](Notebooks/07-Mechanoreceptor-Adaptation.ipynb) contains the equations, simulation protocols, executed figures, and numerical comparisons.

## Results

At 1 mm step indentation, SA-I and SA-II retain late firing rates of 142 and 138 Hz, respectively. RA-I and PC become silent during the hold. At 0.1 mm vibration amplitude, RA-I reaches 32 Hz at 20 Hz, while PC reaches 125 Hz at 250 Hz. The effective rate-decay time constants of SA-I and SA-II are 142.3 and 493.1 ms. Short ramps recruit PC, with two spikes at each transition for 2 and 5 ms ramps. All 66 numerical checks pass.

## Figures

![Firing rates as a function of indentation depth.](Figures/02_Indentation_Response.png)

![Vibration tuning and phase measures across the four receptor classes.](Figures/06_Vibration_Tuning.png)

The [Figures](Figures) directory contains all 13 figures in PNG, PDF, and SVG formats. The [Results](Results) directory contains the 17 numerical tables and run metadata. The notebook also writes a compressed NumPy archive of the simulation trajectories when executed.

## Running the notebook

Install dependencies with `pip install -r requirements.txt` and run the notebook in Jupyter or Google Colab.

## Limitations

The mechanical filters and transduction gains are illustrative parameters. The model omits spatial skin mechanics and has not been fitted to human afferent recordings; the firing rates and tuning peaks depend on stimulus amplitude and the selected gains.
