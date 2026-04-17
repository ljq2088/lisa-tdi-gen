"""Demo: batch generate 8 EMRI TDI-A signal+noise samples."""
import sys
sys.path.insert(0, "/home/ljq/code/proj/lisa-tdi-gen")
import numpy as np
from src.waveform import emri_tdi_a
from src.generate import generate_dataset

T, dt = 0.05, 10.0  # 0.05 yr, 10 s cadence

signals = []
for e0 in [0.1, 0.2, 0.3, 0.4]:
    _, hA = emri_tdi_a(
        M=1e6, mu=10.0, a=0.9, p0=12.0, e0=e0, x0=1.0,
        dist=1.0, qS=0.5, phiS=1.5, qK=0.3, phiK=1.2,
        Phi_phi0=0.0, Phi_theta0=0.0, Phi_r0=0.0,
        T=T, dt=dt,
    )
    signals.append(hA)

signals += [None] * 4

ds = generate_dataset(signals, T=T * 365.25 * 24 * 3600, dt=dt, channel="A", seed=0)
print(f"Dataset shape: {ds['data'].shape}")
print(f"Signal RMS (e=0.1): {ds['signal'][0].std():.3e}")
print(f"Noise  RMS:         {ds['noise'][0].std():.3e}")
print(f"Data   RMS:         {ds['data'][0].std():.3e}")