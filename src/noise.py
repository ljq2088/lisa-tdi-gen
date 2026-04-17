import numpy as np
from lisatools.sensitivity import get_sensitivity


def lisa_noise_td(T, dt, channel="A", seed=None):
    rng = np.random.default_rng(seed)
    N = int(T / dt)
    freqs = np.fft.rfftfreq(N, d=dt)
    freqs[0] = freqs[1]
    sens_map = {"A": "A1TDISens", "E": "E1TDISens", "T": "T1TDISens"}
    psd = get_sensitivity(freqs, sens_fn=sens_map[channel], return_type="PSD")
    white = rng.standard_normal(len(freqs)) + 1j * rng.standard_normal(len(freqs))
    colored = white * np.sqrt(psd * N / (2 * dt))
    noise = np.fft.irfft(colored, n=N)
    return np.arange(N) * dt, noise
