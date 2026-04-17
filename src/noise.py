import numpy as np
from lisatools.sensitivity import get_sensitivity


def lisa_noise_td(T, dt, channel='A', seed=None):
    if seed is not None:
        np.random.seed(seed)
    N = int(T / dt)
    freqs = np.fft.rfftfreq(N, d=dt)
    freqs[0] = freqs[1]
    sens_fn = {'A': 'A1TDISens', 'E': 'E1TDISens', 'T': 'T1TDISens'}[channel]
    psd = get_sensitivity(freqs, sens_fn=sens_fn, return_type='PSD')
    white = (np.random.randn(len(freqs)) + 1j * np.random.randn(len(freqs)))
    colored = white * np.sqrt(psd * N / (2 * dt))
    noise = np.fft.irfft(colored, n=N)
    t = np.arange(N) * dt
    return t, noise
