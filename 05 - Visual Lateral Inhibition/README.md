# Visual Lateral Inhibition

A one-dimensional rate network of 100 neurons models lateral interactions over a 5 mm visual field. The neurons are spaced 50 µm apart, with a narrow excitatory Gaussian (50 µm) and a broader inhibitory Gaussian (150 µm). I compare uncoupled, center-only, and center-surround responses to edges, ramps, bars, and gratings.

## Notebook

[Visual Lateral Inhibition](Notebooks/05-Visual-Lateral-Inhibition.ipynb) contains the network equations, simulation protocols, and executed results.

## Results

For the primary rate function, the contraction bound is 0.69714, and the center-surround network produces an edge enhancement of 34.76% relative to the interior plateau. On the finer periodic lattice, the relative modulation gain reaches 1.43573 at 0.0028 cycles/µm and approaches one at high frequencies.

### Network and receptive field

![Lateral weights, connectivity, and rate functions.](Figures/01_Network_and_Receptive_Field.png)

[PDF](Figures/01_Network_and_Receptive_Field.pdf)

### Edges and contrast

![Spatial rate profiles and edge enhancement as a function of contrast.](Figures/02_Edges_and_Contrast.png)

[PDF](Figures/02_Edges_and_Contrast.pdf)

### Ramps and Mach bands

![Responses to luminance ramps and departures from the homogeneous equilibrium.](Figures/03_Ramps_and_Mach_Bands.png)

[PDF](Figures/03_Ramps_and_Mach_Bands.pdf)

### Bar width selectivity

![Spatial rate profiles for bars of different widths.](Figures/04_Bar_Width_Selectivity.png)

[PDF](Figures/04_Bar_Width_Selectivity.pdf)

### Spatial frequency response

![Spatial aliasing and modulation gain on the original and finer lattices.](Figures/05_Spatial_Frequency_and_Aliasing.png)

[PDF](Figures/05_Spatial_Frequency_and_Aliasing.pdf)

### Stability and numerical accuracy

![Weight spectrum, alternative gain convention, and Fourier prediction errors.](Figures/06_Stability_and_Validation.png)

[PDF](Figures/06_Stability_and_Validation.pdf)

The [Results](Results) directory contains the simulation tables, numerical checks, and rate profiles in a compressed NumPy archive (`profiles.npz`). Each figure is also available in SVG format.

## Running the notebook

Install the dependencies with `pip install -r requirements.txt` and execute the notebook in Jupyter or Google Colab.

## Limitations

The primary model uses a finite one-dimensional lattice with open boundaries, unnormalized weights, and diagonal self-coupling. Its ramp responses describe firing-rate changes; perceived brightness is outside the model scope. Gratings above 0.01 cycles/µm alias on the original lattice. The steeper alternative rate function leads to a nonconvex equilibrium problem with potentially multiple stationary solutions.
