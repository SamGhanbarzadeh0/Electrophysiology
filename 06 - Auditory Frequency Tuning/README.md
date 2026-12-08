# Auditory Frequency Tuning and Population Coding

I model cochlear frequency selectivity with 30 fourth-order gammatone filters, logarithmically spaced between 200 Hz and 8 kHz. Each channel drives a leaky integrate-and-fire neuron through half-wave rectification and 500 Hz low-pass filtering. The simulations cover pure tones at 60 dB SPL, two-tone mixtures, a C-major triad, and synthesized speech.

## Notebook

[Auditory Frequency Tuning and Population Coding](Notebooks/06-Auditory-Frequency-Tuning-and-Population-Coding.ipynb) contains the model, simulation protocols, and executed results. The [speech stimulus](Notebooks/speech_pcm.json) contains the original 32 kHz PCM samples of the eSpeak phrase "Neural coding of sound".

## Results

All 313 pure-tone frequencies elicit a response in at least one channel. The median absolute place-decoding error is 52.16 cents. Filter Q10 ranges from 2.40 to 5.01, while neural Q10 ranges from 2.38 to 5.05.

### Gammatone filter bank

![Impulse responses and frequency selectivity across the filter bank.](Figures/01_Gammatone_Filterbank.png)

[PDF](Figures/01_Gammatone_Filterbank.pdf)

### Acoustic input and neural response

![Single-channel filtering, transduction, and membrane voltage.](Figures/02_Acoustic_to_Neural_Response.png)

[PDF](Figures/02_Acoustic_to_Neural_Response.pdf)

### Pure-tone tuning and place coding

![Population firing rates and frequency decoding across the tone sweep.](Figures/03_Tone_Tuning_and_Place_Code.png)

[PDF](Figures/03_Tone_Tuning_and_Place_Code.pdf)

### Quality factors

![Filter bandwidth and neural threshold tuning.](Figures/04_Quality_Factors.png)

[PDF](Figures/04_Quality_Factors.pdf)

### Two tones and a chord

![Population responses to simultaneous frequency components.](Figures/05_Two_Tone_and_Chord.png)

[PDF](Figures/05_Two_Tone_and_Chord.pdf)

### Speech population code

![Time-varying activity elicited by synthesized speech.](Figures/06_Speech_Population_Code.png)

[PDF](Figures/06_Speech_Population_Code.pdf)

### Numerical accuracy

![Filter magnitude errors and LIF time-step comparisons.](Figures/07_Numerical_Validation.png)

[PDF](Figures/07_Numerical_Validation.pdf)

The [Results](Results) directory contains the numerical tables and four compressed NumPy archives under [trajectories](Results/trajectories). The archives contain 25 distinct array keys covering pure tones, the single-channel example, complex tones, and speech. Load the arrays with `numpy.load`; the notebook also writes the complete `simulation_trajectories.npz` archive when executed.

## Running the notebook

Install dependencies with `pip install -r requirements.txt`. Open the notebook in Jupyter with `Notebooks` as its working directory so the speech JSON is available.

## Limitations

The transduction model uses a smoothed envelope and omits carrier phase locking. Drive gain and neural thresholds depend on the chosen calibration, and relative cochlear position follows the logarithmic channel index. Speech is synthesized, closely spaced components may excite overlapping channels, and spike timing is limited to the 4 kHz neural sampling grid.
