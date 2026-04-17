"""Demo: generate LISA TDI-A noise and plot PSD."""
import numpy as np
import sys
sys.path.insert(0, "..")
from src.noise import lisa_noise_td

T = 3600.0
dt = 5.0

t, noise = lisa_noise_td(T, dt, channel="A", seed=42)
print(f"Generated {len(t)} samples, dt={dt}s, T={T}s")
print(f"Noise RMS: {noise.std():.3e}")

N = len(noise)
freqs = np.fft.rfftfreq(N, d=dt)
psd_est = (np.abs(np.fft.rfft(noise))**2) * (2 * dt / N)
print(f"PSD at 1mHz: {np.interp(1e-3, freqs, psd_est):.3e} Hz^-1")
